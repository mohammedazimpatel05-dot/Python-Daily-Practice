def calculate_metrics(data):
    if not data:  # Prevents a ZeroDivisionError if the list is empty
        return {"total": 0, "avg": 0}
        
    total = sum(data)
    return {
        "total": total, 
        "avg": total / len(data)
    }

# Example usage:
numbers = [10, 20, 30]
print(calculate_metrics(numbers))  

# Output: {'total': 60, 'avg': 20.0}
