from django.db import models

# =========================
# MEMBER MODEL
# =========================
class Member(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, blank=True, null=True)
    kra = models.CharField(max_length=50, blank=True, null=True)
    kin = models.CharField(max_length=100, blank=True, null=True)
    join_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# =========================
# CONTRIBUTION MODEL
# =========================
class Contribution(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.member.name} - Ksh {self.amount}"