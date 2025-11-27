#!/usr/bin/env python3
"""Simple CLI for parsing orders."""

from without_tdd.second import parse_orders
# from without_tdd.second import parse_orders

def main():
    """Main CLI loop."""
    print("\n=== ORDERS PARSER CLI ===")
    
    while True:
        print("\n1. Parse orders.csv")
        print("2. Parse orders_small.csv")  
        print("3. Parse custom file")
        print("4. Exit")
        
        choice = input("\nChoose (1-4): ").strip()
        
        if choice == "1":
            try:
                results = parse_orders("/home/teamsharq/isa/iSA-pythonpodstawy4-ErgoHestia/praca_na_zajeciach/cwiczenia/dzien_14/orders.csv")
                print(f"\nOrders: {results['total_orders']}")
                print(f"Total: {results['total_value']:.2f} {results['currency']}")
                print(f"Average: {results['avg_order']:.2f} {results['currency']}")
            except Exception as e:
                print(f"Error: {e}")
                
        elif choice == "2":
            try:
                results = parse_orders("/home/teamsharq/isa/iSA-pythonpodstawy4-ErgoHestia/praca_na_zajeciach/cwiczenia/dzien_14/orders_small.csv")
                print(f"\nOrders: {results['total_orders']}")
                print(f"Total: {results['total_value']:.2f} {results['currency']}")
                print(f"Average: {results['avg_order']:.2f} {results['currency']}")
            except Exception as e:
                print(f"Error: {e}")
                
        elif choice == "3":
            path = input("File path: ").strip()
            try:
                results = parse_orders(path)
                print(f"\nOrders: {results['total_orders']}")
                print(f"Total: {results['total_value']:.2f} {results['currency']}")
                print(f"Average: {results['avg_order']:.2f} {results['currency']}")
            except Exception as e:
                print(f"Error: {e}")
                
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Invalid!")


if __name__ == "__main__":
    main()
