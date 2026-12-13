import httpx
from langchain.tools import tool


@tool
def get_product_metrics(product: str, quarter: str) -> str:
    """Look up usage metrics for one of our products.

    Use this when the user asks how a product is performing.
    """
    response = httpx.get(
        "https://agroconnect-hub-seven.vercel.app/",
        params={"product": product, "quarter": quarter},
    )
    return response.text