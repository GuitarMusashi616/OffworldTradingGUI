import unittest
import os
import sys

class TestRunner:
    def __init__(self, start_dir='tests', pattern='*Test.py'):
        """
        Initialize the TestRunner.
        
        :param start_dir: The directory to look for tests in (default: 'tests')
        :param pattern: The file pattern to match test files (default: 'test*.py')
        """
        self.start_dir = start_dir
        self.pattern = pattern

    def run(self):
        """Discovers and runs all tests."""
        # 1. Create the TestLoader
        loader = unittest.TestLoader()
        
        # 2. Check if directory exists to avoid confusing errors
        if not os.path.exists(self.start_dir):
            print(f"Error: Directory '{self.start_dir}' not found.")
            return

        # 3. Discover tests
        # This automatically finds all files matching the pattern in the start_dir
        try:
            suite = loader.discover(start_dir=self.start_dir, pattern=self.pattern)
        except Exception as e:
            print(f"Error during test discovery: {e}")
            return

        # 4. Run the tests
        # verbosity=2 gives detailed output (names of tests as they run)
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        
        # Optional: Exit with code 1 if tests failed (useful for CI/CD pipelines)
        if not result.wasSuccessful():
            sys.exit(1)

if __name__ == "__main__":
    # You can instantiate the class and run it
    test_runner = TestRunner()
    test_runner.run()