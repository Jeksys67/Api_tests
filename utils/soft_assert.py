class SoftAssert:
    def __init__(self):
        self.errors = []

    def equal(self, actual, expected, message):
        if actual != expected:
            self.errors.append(
                f"{message}, Actual: '{actual}', Expected: '{expected}'"
            )

    def assert_all(self):
        if self.errors:
            raise AssertionError("\n".join(self.errors))