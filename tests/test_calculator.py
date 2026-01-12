from calculator.calculator import Calculator 

class TestCalculator: 
    def test_add(self): 
        # arrange 
        a = 8 
        b = 2 
        cal = Calculator() 
        
        # act 
        result = cal.divide(a, b) 
        
        # assert 
        expected = 4
        assert result == expected 