from re import search


raw_tickets = [ 
{"ticket_id": "TCK001", "movie": "Avengers: Endgame", "price": 120000, "seat": "A12", "status": 
"booked"}, 
{"ticket_id": " tck002 ", "movie": "Spider-man: No Way Home", "price": 150000, "seat": "B05", "status": 
"available"}, 
{"ticket_id": "TCK003", "movie": "The Batman", "price": 130000, "seat": "C08", "status": "booked"}, 
{"ticket_id": "TCK004", "movie": "Superman: Legacy", "price": 140000, "seat": "D10", "status": 
"cancelled"}, 
{"ticket_id": "TCK005", "movie": "Ironman: Rise of Technovore", "price": 160000, "seat": "E15", "status": 
"booked"} 
] 

# 1. Chuẩn hóa 
def clean_and_validate_tickets(tickets):
    perfect_ticket_id = []
    for i in tickets:
        ticket_id = i["ticket_id"].strip().upper()
        if not ticket_id.startswith("TCK"):
            continue

        last_ticket_id = ticket_id[3:]
        if len(last_ticket_id) < 3 or not last_ticket_id.isdigit():
            continue

        fix_id = i.copy()
        fix_id["ticket_id"] = ticket_id
        perfect_ticket_id.append(fix_id)
    return perfect_ticket_id

ticket_check = clean_and_validate_tickets(raw_tickets)
print(ticket_check)

# 2. Tìm kiếm
def search_tickets(tickets, max_price, status=None):
    filter_ticket = []
    for i in tickets:
        filter_id = i.copy()
        if filter_id["price"] > max_price:
            continue

        if status is not None and status != filter_id["status"]:
            continue

        filter_ticket.append(filter_id)
    return filter_ticket

ticket_check = search_tickets(raw_tickets, 140000, "booked")
print(ticket_check)

# 3. Sắp xếp
def sort_tickets_by_price_asc(tickets):

    sort_id = tickets.copy()
    n = len(sort_id)
    for i in range(n - 1):
        swaped = False
        for j in range(n - 1 - i):
            if sort_id[j]['price'] > sort_id[j + 1]['price']: 
                sort_id[j], sort_id[j + 1] = sort_id[j + 1], sort_id[j]
                swaped = True
        if not swaped:
            break
    return sort_id

ticket_check = sort_tickets_by_price_asc(raw_tickets)
print(ticket_check)



