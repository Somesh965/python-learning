'''Design a Subscription class that:
• Tracks how many total subscriptions have been created (shared across all users).
• Allows each user to upgrade or downgrade their subscription using a function that
depends on that user’s data only.
• Provides a utility function that checks whether a given plan name is valid (e.g.,
"Basic", "Pro", "Elite").
• Should also provide a way to update the global discount percentage applied to all
subscriptions at billing time.
Create multiple subscriptions, validate various plan names, update the global
discount, and show how billing changes for each user.'''


class subscription:
    total_subcriptions=0
    def __init__(self,name):
        self.name=name
        self.sub=false
    def upgrade_sub(self,sub):
        self.sub=sub
    @staticmethod
    def check_plan(amount):
        if amount>100
            if amount>1000:
                print("Elite")
            elif amount