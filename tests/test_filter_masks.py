import torch
import unittest


class TestFilterMasksRedundancy(unittest.TestCase):
    def test_logical_and_idempotent(self):
        """The simplification in filter_masks is safe because
        (curr & comp) & curr == curr & comp for binary masks.
        """
        for dtype in (torch.bool, torch.uint8):
            curr = torch.tensor([[1, 0, 1], [0, 1, 1]], dtype=dtype)
            comp = torch.tensor([[1, 1, 0], [0, 1, 1]], dtype=dtype)
            intersection = torch.logical_and(curr, comp)
            intersection_curr = torch.logical_and(intersection, curr)
            self.assertTrue(torch.equal(intersection, intersection_curr))


if __name__ == "__main__":
    unittest.main()
