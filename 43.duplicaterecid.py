n=int(input("Number of records: "))
records = [dict(input("Enter key:value pairs separated by space: ").split(':') for _ in range(int(input("Pairs in record: ")))) for _ in range(n)]
duplicates = [r for r in records if records.count(r) > 1]
print("Duplicate records:", duplicates)
