import unittest

from orders import BOOK, Bookshop, Order, first_attempt, run_case


class OrderTests(unittest.TestCase):
    def test_client_sees_identical_timeouts(self):
        for lost in ("request", "reply"):
            with self.subTest(lost=lost):
                with self.assertRaisesRegex(TimeoutError, "^No confirmation received[.]$"):
                    first_attempt(Bookshop(), lost=lost)

    def test_lookup_has_no_side_effects(self):
        for lost, expected in (("request", None), ("reply", Order(401, BOOK))):
            with self.subTest(lost=lost):
                shop = run_case(lost, "look up A17")
                self.assertEqual(shop.lookup("A17"), expected)
                self.assertEqual(shop.receipts(), () if expected is None else (expected,))

    def test_same_key_produces_one_order_in_either_case(self):
        for lost in ("request", "reply"):
            with self.subTest(lost=lost):
                shop = run_case(lost, "retry A17")
                self.assertEqual(shop.lookup("A17"), Order(401, BOOK))
                self.assertEqual(shop.receipts(), (Order(401, BOOK),))

    def test_new_key_duplicates_order_after_lost_reply(self):
        shop = run_case("reply", "retry A18")
        self.assertEqual(shop.lookup("A17"), Order(401, BOOK))
        self.assertEqual(shop.lookup("A18"), Order(402, BOOK))
        self.assertEqual(len(shop.receipts()), 2)

    def test_new_key_after_lost_request(self):
        shop = run_case("request", "retry A18")
        self.assertIsNone(shop.lookup("A17"))
        self.assertEqual(shop.lookup("A18"), Order(401, BOOK))
        self.assertEqual(shop.receipts(), (Order(401, BOOK),))

    def test_key_cannot_be_reused_for_different_content(self):
        shop = Bookshop()
        original = shop.buy("A17", BOOK)
        with self.assertRaises(ValueError):
            shop.buy("A17", "A Field Guide to Clouds")
        self.assertEqual(shop.receipts(), (original,))

    def test_reader_explicitly_wants_another_copy(self):
        shop = Bookshop()
        first = shop.buy("A17", BOOK)
        self.assertEqual(shop.buy("A17", BOOK), first)
        # Here the reader has explicitly approved a second purchase.
        self.assertEqual(shop.buy("A18", BOOK), Order(402, BOOK))
        self.assertEqual(len(shop.receipts()), 2)

    def test_blank_inputs_leave_shop_unchanged(self):
        shop = Bookshop()
        for key, title in ((" ", BOOK), ("A17", "")):
            with self.assertRaises(ValueError):
                shop.buy(key, title)
        self.assertEqual(shop.receipts(), ())


if __name__ == "__main__":
    unittest.main()
