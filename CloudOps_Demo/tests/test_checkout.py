import unittest

import httpx

from app.main import app


class CheckoutTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.client = httpx.AsyncClient(
            transport=httpx.ASGITransport(app=app), base_url="http://test"
        )
        self.addAsyncCleanup(self.client.aclose)

    async def test_health(self):
        response = await self.client.get("/health")
        self.assertEqual(response.json(), {"status": "ok"})

    async def test_negative_amount(self):
        response = await self.client.get("/checkout?subtotal=-1")
        self.assertEqual(response.status_code, 422)

    async def check_quote(self, amount, expected_fee):
        response = await self.client.get("/checkout", params={"subtotal": amount})
        self.assertEqual(response.status_code, 200)
        quote = response.json()
        self.assertEqual(
            quote["delivery"], expected_fee,
            f"GET /checkout subtotal={amount} expected delivery={expected_fee} "
            f"actual delivery={quote['delivery']} actual total={quote['total']}"
        )
        self.assertEqual(quote["total"], amount + expected_fee)

    async def test_below_threshold(self):
        await self.check_quote(499, 40)

    async def test_free_delivery_at_threshold(self):
        await self.check_quote(500, 0)

    async def test_above_threshold(self):
        await self.check_quote(501, 0)
