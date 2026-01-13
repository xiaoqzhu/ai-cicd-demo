class PriceCalculator:
    """
    电商价格计算器类
    
    用于计算商品最终价格和积分需求
    """
    
    def calculate_final_price(self, original_price, discount_coupon, points_value):
        """
        计算商品最终支付价格
        
        Args:
            original_price (float): 商品原价
            discount_coupon (float): 优惠券金额
            points_value (float): 积分抵扣金额
            
        Returns:
            float: 最终支付价格
        """
        final_price = original_price - discount_coupon - points_value
        return final_price
    
    def calculate_points_needed(self, price):
        """
        计算购买商品所需的积分数量
        
        Args:
            price (float): 商品价格
            
        Returns:
            int: 所需积分数量（100积分=1元）
        """
        points_needed = int(price * 100)
        return points_needed