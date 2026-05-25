'''Create a Membership class for a gym that:
• Stores a shared renewal reminder interval (e.g., 30 days) that applies to all members.
• Allows each member to check their own membership details and whether they are
active based on expiry date.
• Provides a helper that verifies whether a date string is in correct YYYY-MM-DD format.
• Should allow modifying the shared renewal reminder interval and applying it during
renewal calculations for all members.
Create members, test date validation, modify reminder intervals, and generate renewal status
reports.'''
from operator import truediv


class membership:
    renewal_interval=30
    def __init__(self,active):
        self.active=active
    @classmethod
    def update_renewal(cls,nri):
        cls.renewal_interval=nri
    def renewal(self,paid):
        if paid==True:
            self.active=True
