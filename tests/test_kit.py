import unittest, mcp_scaffold
class T(unittest.TestCase):
    def test_gen(self):
        self.assertIn('tools/list', mcp_scaffold.generate_python_mcp('s','t','d'))
if __name__=='__main__': unittest.main()
