import contextlib
import importlib
import io
import threading
import unittest

chain, router, parallel, manager, reviewer = [importlib.import_module(name) for name in
                                              ["1_chain", "2_router", "3_parallel", "4_manager", "5_reviewer"]]


class PatternsTest(unittest.TestCase):
    def test_chain_stops_on_a_bad_step(self):
        with self.assertRaises(ValueError):
            chain.write_post(lambda prompt: "only one fact", "bees")

    def test_router_handles_a_made_up_label(self):
        self.assertEqual(router.route(lambda prompt: "Refund.", "x"), "refund")
        self.assertEqual(router.route(lambda prompt: "banana", "x"), "other")

    def test_parallel_really_runs_together(self):
        together = threading.Barrier(3, timeout=5)  # Fails unless all three calls are open at once.
        self.assertEqual(parallel.review(lambda prompt: together.wait() is None or "NO", "x"), [])
        self.assertEqual(parallel.review(parallel.practice, "90% of users, a@b.c"), ["facts", "privacy"])

    def test_manager_limits_the_workers(self):
        ask = lambda prompt: str(["part"] * 50).replace("'", '"') if prompt.startswith("Split") else "ok"
        self.assertEqual(len(manager.do(ask, "x")[0]), manager.MOST_WORKERS)

    def test_reviewer_fixes_or_gives_up(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(reviewer.problems(reviewer.write(reviewer.practice, "12 words at most")), [])
            with self.assertRaises(RuntimeError):
                reviewer.write(lambda prompt: "Always wrong!", "x")


if __name__ == "__main__":
    unittest.main()
