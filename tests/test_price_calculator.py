import pytest
from src.price_calculator import PriceCalculator


class TestPriceCalculator:
    """价格计算器单元测试"""
    
    def setup_method(self):
        """测试前初始化"""
        self.calculator = PriceCalculator()
    
    def test_normal_calculation(self):
        """测试正常价格计算场景"""
        # 原价100元，优惠券20元，积分抵扣10元
        result = self.calculator.calculate_final_price(100.0, 20.0, 10.0)
        assert result == 70.0
    
    def test_no_discount(self):
        """测试无优惠场景"""
        # 原价100元，无优惠券，无积分抵扣
        result = self.calculator.calculate_final_price(100.0, 0.0, 0.0)
        assert result == 100.0
        
        # 原价100元，有优惠券但无积分
        result = self.calculator.calculate_final_price(100.0, 15.0, 0.0)
        assert result == 85.0
        
        # 原价100元，无优惠券但有积分
        result = self.calculator.calculate_final_price(100.0, 0.0, 5.0)
        assert result == 95.0
    
    def test_points_calculation(self):
        """测试积分计算功能"""
        # 测试不同价格的积分计算
        result = self.calculator.calculate_points_needed(50.0)
        assert result == 5000  # 50元 = 5000积分
        
        result = self.calculator.calculate_points_needed(0.0)
        assert result == 0  # 0元 = 0积分
        
        result = self.calculator.calculate_points_needed(123.45)
        assert result == 12345  # 123.45元 = 12345积分