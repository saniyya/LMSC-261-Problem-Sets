//
//  main.c
//  ConcertCalculator
//
//  Created by Saniyya Rivera on 11/30/26.
//

#include <stdlib.h>
#include <stdio.h>


float calculateTotal(float ticketCost, int ticketsPurchased) {
    return ticketCost * ticketsPurchased;
}

float calculateRevenue(float ticketCost, int venueCapacity) {
    return ticketCost * venueCapacity;
}


int main(int argc, const char * argv[]) {
    char concertName[] = "Jazz Night";
    float ticketCost = 25;
    int ticketsPurchased = 3;
    int venueCapacity = 200;
    
    float total = calculateTotal(ticketCost, ticketsPurchased);
    float potRevenue = calculateRevenue(ticketCost, venueCapacity);
    
    printf("Concert: %s\n", concertName);
    printf("Ticket Price: $%.2f\n", ticketCost);
    printf("Tickets Purchased: %d\n", ticketsPurchased);
    printf("Purchase Total: $%.2f\n",total);
    printf("Venue Capacity: %d\n", venueCapacity);
    printf("Potential Revenue: $%.2f\n", potRevenue);
    
    return EXIT_SUCCESS;
}


