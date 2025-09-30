
stock_list={
	
}


def add():
	product_name=input("pl enter product_name : ")
	product_price=int(input("pl enter product_price : "))
	product_number=int(input("pl enter product_number : "))
	get_id=len(stock_list)+1

	stock_list[get_id]=[product_name,product_price,product_number]

	print("done successfully.")
	return stock_list


def show():
	print(stock_list)



while True:
	get_input=int(input("\n1.add\n2.remove\n3.show\n4.search\n5.exit\n"))

	if get_input==1:
		add()
	elif get_input==2:
		the_stock_part()
	elif get_input==3:
		show() 
	elif get_input==4:
		search()
	elif get_input==5:
		break

# print(add())
# print(show())