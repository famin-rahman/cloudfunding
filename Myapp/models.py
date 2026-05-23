from django.db import models

# Create your models here.
class login(models.Model):
    username=models.CharField(max_length=100,unique=True)
    password=models.CharField(max_length=20)
    type=models.CharField(max_length=100)

class user(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    ID_TYPES = [
        ('Aadhaar', 'Aadhaar'),
        ('PAN', 'PAN'),
        ('Passport', 'Passport'),
        ('Driving License', 'Driving License'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    LOGIN = models.ForeignKey(login, on_delete=models.CASCADE)
    photo = models.ImageField(upload_to='user_photos/')
    name = models.CharField(max_length=100)
    dob = models.DateField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    housename = models.CharField(max_length=100)
    place = models.CharField(max_length=50)
    district = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    pincode = models.CharField(max_length=10)
    id_type = models.CharField(max_length=30, choices=ID_TYPES)
    id_number = models.CharField(max_length=50)
    id_proof = models.FileField(upload_to='user_idproofs/', null=True, blank=True)
    wallet_address = models.CharField(max_length=200, unique=True, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class complaint(models.Model):
    date=models.DateField()
    USER = models.ForeignKey(user, on_delete=models.CASCADE)
    status=models.CharField(max_length=200)
    complaint=models.CharField(max_length=200)
    reply=models.CharField(max_length=200)

class organization(models.Model):
    ORG_TYPES = [
        ('NGO', 'NGO'),
        ('Trust', 'Trust'),
        ('Society', 'Society'),
        ('Foundation', 'Foundation'),
    ]

    LOGIN = models.ForeignKey(login, on_delete=models.CASCADE)
    organizationname = models.CharField(max_length=100)
    org_type = models.CharField(max_length=50, choices=ORG_TYPES)
    description = models.TextField()
    registration_number = models.CharField(max_length=100)
    registration_certificate = models.FileField(upload_to='certificates/')
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    website = models.URLField(blank=True, null=True)
    address = models.TextField(null=True, blank=True)
    place = models.CharField(max_length=50)
    district = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    pincode = models.CharField(max_length=10)
    owner_name = models.CharField(max_length=100)
    id_proof = models.FileField(upload_to='idproofs/')
    logo = models.ImageField(upload_to='logos/')
    status = models.CharField(max_length=20, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)


class charity_request(models.Model):
    date=models.DateField()
    donation_amount=models.FloatField()
    request_date=models.DateField()
    donation_motive=models.CharField(max_length=200)
    discription=models.CharField(max_length=200)
    document1=models.CharField(max_length=100)
    document2 = models.CharField(max_length=100)
    document3 = models.CharField(max_length=100)
    status = models.CharField(max_length=50,default="pending")
    ORGANIZATION = models.ForeignKey(organization,on_delete=models.CASCADE)



class Reqstatus(models.Model):
    policyid=models.CharField(max_length=100,default="")
    status=models.CharField(max_length=100,default="")


class Refund(models.Model):
    date = models.DateField()
    amount = models.CharField(max_length=100)
    USER = models.ForeignKey(user, on_delete=models.CASCADE)

class Expense(models.Model):
    CHARITY_REQUEST = models.ForeignKey(charity_request, on_delete=models.CASCADE, default=1)
    date = models.DateField()
    amount = models.FloatField()
    purpose = models.CharField(max_length=100, default='')
    file = models.CharField(max_length=500, default='')

class Donation(models.Model):
    CHARITY_REQUEST = models.ForeignKey(charity_request, on_delete=models.CASCADE)
    USER = models.ForeignKey(user, on_delete=models.CASCADE)
    amount = models.FloatField()
    date = models.DateField()
    address = models.CharField(max_length=255, default='')
    transaction_hash = models.CharField(max_length=255, default='')
