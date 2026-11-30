class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        self.products = {}
        for i, product in enumerate(products):
            self.products[product] = prices[i]
        

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.customer_count += 1
        total = 0
        for i, prod in enumerate(product):
            total += self.products[prod] * amount[i]
        
        if self.customer_count % self.n == 0:
            total = total - total * (self.discount / 100)
            
        return total


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)