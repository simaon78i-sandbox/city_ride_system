import math
import datetime

class PricingManager:

    def calculate_rent_price(self,bike,start_datetime,expected_datetime):
        diff = expected_datetime - start_datetime
        days = diff.days
        hours = math.ceil(diff.seconds / 3600)
        return bike.hourly_price*hours + bike.daily_price*days

    def calculate_penalty(self,diff):
        fee = 0
        if datetime.timedelta(hours=0)<diff<datetime.timedelta(hours=1):
            fee = 20
        elif diff<=datetime.timedelta(hours=3):
            fee = 50
        elif diff>datetime.timedelta(hours=3):
            fee = 100
        return fee

