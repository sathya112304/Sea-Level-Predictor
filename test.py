import unittest
import matplotlib
matplotlib.use('Agg')
import sea_level_predictor as slp

class TestSeaLevelPredictor(unittest.TestCase):
    def test_draw_plot(self):
        fig = slp.draw_plot()
        self.assertIsInstance(fig, matplotlib.figure.Figure)

if __name__ == "__main__":
    unittest.main()