def get_books(filename):
    """Задание 1: Парсинг CSV и возврат списка списков с преобразованием типов."""
    books = []
    with open(filename, 'r', encoding='utf-8') as f:
        next(f, None)
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split('|')
            books.append([
                parts[0],             
                parts[1],               
                parts[2],               
                int(parts[3]),          
                float(parts[4])         
            ])
    return books


def filtered_books(books, keyword):
    """Задание 2: Фильтрация по подстроке в названии и объединение title + author."""
    result = []
    keyword_lower = keyword.lower()
    
    for isbn, title, author, quantity, price in books:
        if keyword_lower in title.lower():
            combined = f"{title}, {author}"
            result.append([isbn, combined, quantity, price])
            
    return result


def calculate_totals(filtered_list):
    """Задание 3: Возврат списка кортежей (isbn, quantity * price)."""
    return [(book[0], book[2] * book[3]) for book in filtered_list]


if __name__ == "__main__":
    TEST_FILE = "books.csv"
    with open(TEST_FILE, "w", encoding="utf-8") as f:
        f.write("""isbn|title|author|quantity|price
978-1-43545-500-9|Python Prоgramming for the Absolute Beginner|Michael Dawson|10|18.90
978-0-59600-372-2|XSLT Cookbook|Sal Mangano|15|34.60
978-0-32168-056-3|Programming in Python 3|Mark Summerfield|8|27.28
978-1-44935-573-9|Learning Python|Mark Lutz|21|34.20
978-0-47178-597-2|Ajax For Dummies|Steve Holzner|32|11.80
978-1-78439-700-5|Mastering Python Networking|Eric Chou|23|31.49
978-8-59037-986-7|Programming in Lua|Roberto Ierusalimschy|12|37.10
978-1-78439-658-9|Machine Learning in Java|Bostjan Kaluza|45|34.99""")

    # Задание 1
    all_books = get_books(TEST_FILE)
    print("Задание 1 (первые 2 строки):")
    print(all_books[:2])

    # Задание 2
    python_books = filtered_books(all_books, "python")
    print("\n Задание 2 (фильтр 'python'):")
    for b in python_books:
        print(b)

    # Задание 3
    totals = calculate_totals(python_books)
    print("\n Задание 3 (isbn, сумма):")
    for t in totals:
        print(t)