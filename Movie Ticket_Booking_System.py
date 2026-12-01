# 🎬 Mini Project: Movie Ticket Booking System
# Create a class called MovieTicket.
# Requirements
# 1. The class should have a class variable:
#    - theater_name
#    - Set it to "PVR Cinemas"
# 2. The constructor should receive:
#    - Customer name
#    - Movie name
#    - Ticket price
#    - Number of tickets
# 3. Store the customer-specific information as instance variables.
# 4. Create an instance method called book_ticket().
# 5. Inside book_ticket():
#    - Calculate the total ticket amount.
#    - If the total amount is greater than ₹1000, calculate a 10% discount.
#    - Otherwise, there is no discount.
#    - Calculate the final amount.
# 6. The discount and final amount should be stored in local variables inside the method.
# 7. Display:
#    - Theater name
#    - Customer name
#    - Movie name
#    - Number of tickets
#    - Total amount
#    - Discount
#    - Final amount
# 8. Create 3 different customers with different movies, ticket prices, and ticket quantities.
# 9. Call book_ticket() for each customer.


class MovieTickets:
    theater_name = "PVR Cinemas"
    def __init__(self,c_n , m_n , t_p , n_o_t):
        self.customer_name = c_n
        self.movie_name = m_n
        self.ticket_price = t_p
        self.number_of_tickets = n_o_t
        

    def display (self):
        print("===============================================")
        print(f"Customer name :     {self.customer_name}") 
        print(f"Movie name :        {self.movie_name}") 
        print(f"Ticket price :      {self.ticket_price}") 
        print(f"Number of tickets : {self.number_of_tickets}") 
        print(f"Theater name :      {MovieTickets.theater_name}") 

    def boook_tickets (self):

        final_amt = self.ticket_price*self.number_of_tickets
        if final_amt > 1000:
            final_amt = final_amt-(final_amt*0.10)
            return final_amt
        else:
            return final_amt
    

customer_1 = MovieTickets("Vijaylumar Bura","Dhurander 2",850,2)
customer_2 = MovieTickets("Kiran Jagtap","Mirzapur 2",350,3)
customer_3 = MovieTickets("Raj mane","Kalki",200,1)

# #  all customers info
# customer_1.display()
# customer_2.display()
# customer_3.display()

print(customer_1.boook_tickets())
print(customer_2.boook_tickets())
print(customer_3.boook_tickets())
