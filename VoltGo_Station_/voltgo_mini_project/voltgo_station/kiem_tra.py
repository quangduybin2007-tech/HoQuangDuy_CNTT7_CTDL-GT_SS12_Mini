import test_cua_toi
import test_cong_khai


def main():
    passed = 0
    total = 0
    for module in (test_cua_toi, test_cong_khai):
        for name in sorted(dir(module)):
            test = getattr(module, name)
            if name.startswith("test_") and callable(test):
                total += 1
                try:
                    test()
                except Exception as error:
                    print(f"FAIL: {name}: {error}")
                else:
                    passed += 1
                    print(f"PASS: {name}")
    print(f"{passed}/{total} kiểm tra đạt")
    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
