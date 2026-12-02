def domain_checker():
    domains = [
        "mybusiness.com",
        "shop.ng",
        "school.org",
        "blog.net"
    ]

    for domain in domains:
        if domain.endswith(".com"):
            price = 15000
        elif domain.endswith(".ng"):
            price = 8000
        elif domain.endswith(".org"):
            price = 10000
        else:
            price = 12000

        print(domain, "-", price)
        
domain_checker()