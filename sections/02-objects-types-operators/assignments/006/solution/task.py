cart = ["tea", "rice"]
display = cart
receipt = cart.copy()
cart.append("soap")
same_screen = display is cart
unchanged = receipt == ["tea", "rice"]
