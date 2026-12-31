class Solution:
    def calculateTax(self, brackets: List[List[int]], income: int) -> float:
        total_tax = 0.0
        prev_upper = 0
        
        for upper, percent in brackets:
            # Stop if we have already taxed all of the user's income
            if income <= prev_upper:
                break
            
            # Find how many dollars fall into the current bracket
            taxable_income = min(income, upper) - prev_upper
            
            # Calculate tax for this slice and add to total
            total_tax += taxable_income * (percent / 100)
            
            # Update the previous upper bound for the next bracket
            prev_upper = upper
            
        return total_tax