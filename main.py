
import os
import sys
import platform
import subprocess
import webbrowser
from pathlib import Path
import socket
import shutil
import time
from datetime import datetime


# Устанавливаем переменную TERM для подавления предупреждений
os.environ['TERM'] = 'xterm'


class SimpleTUI:
    def __init__(self):
        self.results_dir = Path("allure-results")
        self.report_dir = Path("allure-report")
        self.system = platform.system().lower()

    def clear_screen(self):
        """Очистка экрана с учетом ОС"""
        if self.system == 'windows':
            os.system('cls')
        else:
            os.system('clear')

    def print_header(self, title):
        """Печать заголовка"""
        print("\n" + "=" * 60)
        print(f"🎯 {title}")
        print("=" * 60)

    def print_success(self, message):
        print(f"✅ {message}")

    def print_error(self, message):
        print(f"❌ {message}")

    def print_warning(self, message):
        print(f"⚠️  {message}")

    def print_info(self, message):
        print(f"💡 {message}")

    def wait_for_enter(self, message="Нажмите Enter чтобы продолжить..."):
        input(f"\n{message}")

    def get_choice(self, prompt, choices=None, default=None):
        while True:
            try:
                choice = input(f"{prompt} ").strip()
                if not choice and default is not None:
                    return default
                if choices and choice not in choices:
                    print(f"Допустимые варианты: {', '.join(choices)}")
                    continue
                return choice
            except (KeyboardInterrupt, EOFError):
                print("\n\n👋 Выход...")
                sys.exit(0)

    def get_yes_no(self, prompt, default=True):
        default_text = "Y/n" if default else "y/N"
        while True:
            try:
                response = input(f"{prompt} [{default_text}]: ").strip().lower()
                if not response:
                    return default
                if response in ['y', 'yes', 'да']:
                    return True
                if response in ['n', 'no', 'нет']:
                    return False
                print("Пожалуйста, введите 'y' или 'n'")
            except (KeyboardInterrupt, EOFError):
                print("\n\n👋 Выход...")
                sys.exit(0)


class TestRunner(SimpleTUI):
    def check_allure_available(self):
        try:
            result = subprocess.run(
                ["allure", "--version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            return result.returncode == 0
        except:
            return False

    def find_free_port(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(('', 0))
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            return s.getsockname()[1]

    def cleanup_results(self):
        deleted_files = 0
        try:
            if self.results_dir.exists():
                for item in self.results_dir.glob("*"):
                    try:
                        if item.is_file():
                            item.unlink()
                            deleted_files += 1
                    except Exception as e:
                        self.print_error(f"Не удалось удалить {item}: {e}")

            if self.report_dir.exists():
                try:
                    shutil.rmtree(self.report_dir)
                except Exception as e:
                    self.print_error(f"Не удалось очистить report directory: {e}")

            self.print_success(f"Очистка завершена: удалено {deleted_files} файлов")
            return True
        except Exception as e:
            self.print_error(f"Ошибка при очистке: {e}")
            return False

    def get_test_status(self):
        status = {
            "allure_available": self.check_allure_available(),
            "has_results": False,
            "results_count": 0,
        }

        if self.results_dir.exists():
            json_files = list(self.results_dir.glob("*.json"))
            status["has_results"] = len(json_files) > 0
            status["results_count"] = len(json_files)

        return status

    def run_tests(self, headless=False, mark=None, test_path="tests/", clean_results=False):
        if clean_results:
            self.cleanup_results()

        cmd = [
            sys.executable, "-m", "pytest",
            test_path,
            "-v",
            "--alluredir=allure-results",
            "--strict-markers"
        ]

        if headless:
            cmd.append("--headless")

        if mark:
            cmd.extend(["-m", mark])

        self.print_info(f"Запуск: {' '.join(cmd)}")
        print("-" * 50)

        try:
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                universal_newlines=True
            )

            # Читаем вывод в реальном времени
            for line in iter(process.stdout.readline, ''):
                if line.strip():
                    # Простой парсинг вывода pytest
                    line_clean = line.strip()
                    if "PASSED" in line_clean:
                        print(f"✅ {line_clean}")
                    elif "FAILED" in line_clean or "ERROR" in line_clean:
                        print(f"❌ {line_clean}")
                    elif "SKIPPED" in line_clean:
                        print(f"⚠️  {line_clean}")
                    elif "test_" in line_clean and "::" in line_clean:
                        print(f"🔸 {line_clean}")
                    else:
                        print(f"  {line_clean}")

            process.wait()
            returncode = process.returncode

        except Exception as e:
            self.print_error(f"Ошибка при запуске тестов: {e}")
            returncode = 1

        if self.results_dir.exists():
            json_files = list(self.results_dir.glob("*.json"))
            self.print_info(f"Создано файлов результатов: {len(json_files)}")

        return returncode

    def open_allure_serve(self):
        status = self.get_test_status()

        if not status["allure_available"]:
            self.print_error("Allure не установлен")
            self.print_info("Установите Allure:")
            if self.system == 'windows':
                print("   scoop install allure")
            elif self.system == 'darwin':
                print("   brew install allure")
            else:
                print("   snap install allure")
            return False

        if not status["has_results"]:
            self.print_error("Нет результатов тестов")
            return False

        try:
            port = self.find_free_port()
            self.print_info(f"Запуск сервера на порту {port}...")

            process = subprocess.Popen(
                ["allure", "serve", "allure-results", "--port", str(port)],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )

            # Даем время на запуск
            time.sleep(8)

            url = f"http://localhost:{port}"
            self.print_success(f"Сервер запущен: {url}")

            try:
                if webbrowser.open(url):
                    self.print_success("Браузер открыт автоматически")
                else:
                    self.print_info(f"Перейдите вручную: {url}")
            except:
                self.print_info(f"Откройте вручную: {url}")

            self.wait_for_enter("Нажмите Enter чтобы остановить сервер...")

            process.terminate()
            process.wait()
            return True

        except Exception as e:
            self.print_error(f"Ошибка: {e}")
            return False


def print_banner():
    """Небольшой баннер с логотипом внутри"""
    banner = """
┌──────────────────────────────────────────────┐
│              🚀 STELLAR BURGERS 🍔            │
│                 QA AUTOMATION                │
└──────────────────────────────────────────────┘
    """
    print(banner)
    print(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | 🖥️ {platform.system()} | 🐍 {platform.python_version()}\n")


def show_main_menu():
    runner = TestRunner()

    while True:
        runner.clear_screen()
        print_banner()  # Красивый баннер

        status = runner.get_test_status()
        print(f"📊 Allure: {'✅ Доступен' if status['allure_available'] else '❌ Не доступен'}")
        print(f"📈 Результаты: {status['results_count']} файлов")
        print(f"🖥️  ОС: {platform.system()}")

        runner.print_header("Stellar Burgers Test Runner")

        print("\n🎯 Доступные опции:")
        print("1. 🧪 Запуск всех тестов")
        print("2. 📋 Запуск по категориям")
        print("3. 👻 Headless режим")
        print("4. 🔄 Только упавшие тесты")
        print("5. 📊 Просмотр отчета")
        print("6. 🧹 Очистка результатов")
        print("0. ❌ Выход")

        choice = runner.get_choice("Выберите опцию (0-6):", [str(i) for i in range(7)], "1")

        if choice == "0":
            runner.print_success("До свидания!")
            break
        elif choice == "1":
            run_all_tests(runner)
        elif choice == "2":
            run_by_category(runner)
        elif choice == "3":
            run_headless(runner)
        elif choice == "4":
            run_failed_tests(runner)
        elif choice == "5":
            view_report(runner)
        elif choice == "6":
            cleanup_results(runner)


def run_all_tests(runner):
    runner.print_header("Запуск всех тестов")

    clean = runner.get_yes_no("Очистить предыдущие результаты?")
    returncode = runner.run_tests(clean_results=clean)

    if returncode == 0:
        runner.print_success("Все тесты прошли успешно!")
    else:
        runner.print_error("Некоторые тесты не прошли")

    if runner.get_test_status()["has_results"]:
        if runner.get_yes_no("Открыть отчет Allure?"):
            runner.open_allure_serve()

    runner.wait_for_enter()


def run_by_category(runner):
    runner.print_header("Запуск тестов по категориям")

    categories = {
        "1": {"name": "Восстановление пароля", "mark": "forgot_password"},
        "2": {"name": "Личный кабинет", "mark": "personal_account"},
        "3": {"name": "Основной функционал", "mark": "main_functionality"},
        "4": {"name": "Лента заказов", "mark": "order_feed"},
        "0": {"name": "Выход/Назад", "mark": None}  # Выход из подменю
    }

    print("📋 Категории тестов:")
    for num, cat in categories.items():
        if num == "0":
            print(f"  {num}. {cat['name']} (возврат в главное меню)")
        else:
            print(f"  {num}. {cat['name']}")

    choice = runner.get_choice("Выберите категорию (0-4):", list(categories.keys()), "1")

    if choice == "0":
        runner.print_info("Возврат в главное меню")
        return  # Выход из подменю, возврат в show_main_menu

    category = categories[choice]

    clean = runner.get_yes_no("Очистить предыдущие результаты?")
    runner.print_info(f"Запуск: {category['name']}")

    returncode = runner.run_tests(mark=category["mark"], clean_results=clean)

    if returncode == 0:
        runner.print_success("Тесты прошли успешно!")
    else:
        runner.print_error("Некоторые тесты не прошли")

    if runner.get_test_status()["has_results"] and runner.get_yes_no("Открыть отчет Allure?"):
        runner.open_allure_serve()

    runner.wait_for_enter()


def run_headless(runner):
    runner.print_header("Headless режим")

    clean = runner.get_yes_no("Очистить предыдущие результаты?")
    returncode = runner.run_tests(headless=True, clean_results=clean)

    if returncode == 0:
        runner.print_success("Тесты прошли успешно!")
    else:
        runner.print_error("Некоторые тесты не прошли")

    if runner.get_test_status()["has_results"] and runner.get_yes_no("Открыть отчет Allure?"):
        runner.open_allure_serve()

    runner.wait_for_enter()


def run_failed_tests(runner):
    runner.print_header("Запуск упавших тестов")

    cmd = [sys.executable, "-m", "pytest", "tests/", "--lf", "-v", "--alluredir=allure-results"]

    try:
        result = subprocess.run(cmd)
        returncode = result.returncode
    except Exception as e:
        runner.print_error(f"Ошибка: {e}")
        returncode = 1

    if returncode == 0:
        runner.print_success("Тесты прошли успешно!")
    else:
        runner.print_error("Некоторые тесты не прошли")

    if runner.get_test_status()["has_results"] and runner.get_yes_no("Открыть отчет Allure?"):
        runner.open_allure_serve()

    runner.wait_for_enter()


def view_report(runner):
    runner.print_header("Просмотр отчета")

    status = runner.get_test_status()
    if not status["has_results"]:
        runner.print_error("Нет результатов тестов")
        runner.print_info("Сначала запустите тесты")
    else:
        runner.print_info(f"Найдено {status['results_count']} файлов результатов")
        runner.open_allure_serve()

    runner.wait_for_enter()


def cleanup_results(runner):
    runner.print_header("Очистка результатов")

    if runner.get_yes_no("Вы уверены, что хотите очистить ВСЕ результаты?", False):
        if runner.get_yes_no("Это действие нельзя отменить. Продолжить?", False):
            runner.cleanup_results()
        else:
            runner.print_warning("Очистка отменена")
    else:
        runner.print_warning("Очистка отменена")

    runner.wait_for_enter()


def main():
    try:
        show_main_menu()
    except KeyboardInterrupt:
        print("\n\n👋 Выход...")
    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
        input("Нажмите Enter для выхода...")


if __name__ == "__main__":
    main()