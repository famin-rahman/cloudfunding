import datetime
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from datetime import datetime
# Create your views here.
from Myapp.models import *
import json
from web3 import Web3, HTTPProvider

blockchain_address = 'http://127.0.0.1:7545'
web3 = Web3(HTTPProvider(blockchain_address))
web3.eth.defaultAccount = web3.eth.accounts[0]

compiled_contract_path = r'C:\Users\Lenovo\Desktop\Crowdfunding\crwdbc\build\contracts\Crowdfunding.json'
deployed_contract_addressa = '0x1D2A8311028022fb7EfF95163d34ca954622E3b5'
print(deployed_contract_addressa)



def login_get(request):
    return render(request,"logintemplates.html")

def login_post(request):
    username=request.POST['username']
    password=request.POST['password']
    lobj=login.objects.filter(username=username,password=password)
    if lobj.exists():
        lobj2=login.objects.get(username=username,password=password)
        request.session['lid']=lobj2.id
        if lobj2.type=='admin':
             return HttpResponse('''<script>window.location='/myapp/adminhome_get/'</script>''')
        elif lobj2.type=='organization':
            return HttpResponse('''<script>window.location='/myapp/organiztionhome_get/'</script>''')
        elif lobj2.type=='user':
            return HttpResponse('''<script>window.location='/myapp/userhome_get/'</script>''')
        else:
            return HttpResponse('''<script>window.location='/myapp/login_get/'</script>''')
    else:
        return HttpResponse('''<script>alert('Invalid password or username');window.location='/myapp/login_get/'</script>''')


# -------------------------------admin-------------------------

def admin_changingpassword_get(request):
    return render(request,"admin/admin_changingpassword.html")

def  admin_changingpassword_post(request):
    oldpassword=request.POST['oldpassword']
    newpassword=request.POST['newpassword']
    confirmpassword=request.POST['confirmpassword']
    lid=request.session['lid']
    lob=login.objects.get(id=lid)
    if lob.password==oldpassword:
        if newpassword==confirmpassword:
            lob.password=newpassword
            lob.save()
            return HttpResponse('''<script>alert('User password changed');window.location='/myapp/login_get/'</script>''')
        else:
            return HttpResponse('''<script>alert('Invalid confirm password ');window.location='/myapp/admin_changingpassword_get/'</script>''')
    else:
        return HttpResponse('''<script>alert('Invalid password');window.location='/myapp/admin_changingpassword_get/'</script>''')


def admin_complaintview_get(request):
    r = complaint.objects.all()
    return render(request,"admin/admin_complaintview.html",{'data':r})

def admin_complaintview_post(request):
    fromdate=request.POST['from']
    todate=request.POST['to']
    r=complaint.objects.filter(date__range=[fromdate,todate])
    return render(request,"admin/admin_complaintview.html",{'data':r})

def admin_new_organizationview_get(request):
    r=organization.objects.filter(status='pending')
    return render(request,"admin/admin_new_organizationview.html",{'data':r})

def admin_new_organizationview_post(request):
    search=request.POST['search']
    r=organization.objects.filter(organizationname__icontains=search,status="pending")
    return render(request,"admin/admin_new_organizationview.html",{'data':r})


def approve_organization(request,id):
    ress=login.objects.filter(id=id).update(type='organization')
    res=organization.objects.filter(LOGIN=id).update(status='approve')
    return HttpResponse('''<script>alert('Approved');window.location='/myapp/admin_new_organizationview_get/'</script>''')

def reject_organization(request,id):
    ress = login.objects.filter(id=id).update(type='pending')
    res=organization.objects.filter(LOGIN=id).update(status='reject')
    return HttpResponse('''<script>alert('Rejected');window.location='/myapp/admin_new_organizationview_get/'</script>''')



def adminviewapprovedorganization_get(request):
    r=organization.objects.filter(status='approve')

    return render(request,"admin/adminviewapprovedorganization.html",{'data':r})

def adminviewapprovedorganization_post(request):
    search=request.POST['search']
    r = organization.objects.filter(organizationname__icontains=search,status='approve')

    return render(request,"admin/adminviewapprovedorganization.html",{'data':r})

def adminviewrejectedorganization_get(request):
    r=organization.objects.filter(status='reject')
    return render(request,"admin/adminviewrejectedorganization.html",{'data':r})


def adminviewrejectedorganization_post(request):
    search = request.POST['search']
    r = organization.objects.filter(organizationname__icontains=search,status='reject')
    return render(request,"admin/adminviewrejectedorganization.html",{'data':r})


def Admin_sentreply_get(request,id):
    cobj=complaint.objects.get(id=id)
    return render(request,"admin/Admin_sendreply.html",{'data':cobj})


def Admin_sentreply_post(request):
    id=request.POST['id']
    print(id,"---------")
    reply=request.POST['reply']
    cobj=complaint.objects.get(id=id)
    cobj.reply=reply
    cobj.status='replied'
    cobj.save()
    return HttpResponse(
        '''<script>alert("replied");window.location='/myapp/admin_complaintview_get/'</script>''')


def admin_viewuser_get(request):
    res=user.objects.all()
    return render(request,"admin/admin_viewuser.html",{'data':res})

def admin_viewuser_post(request):
    search=request.POST['search']
    res=user.objects.filter(name__icontains=search)

    return render(request,"admin/admin_viewuser.html",{'data':res})

def adminhome_get(request):
    return render(request,"admin/adminindex.html")


# -----------------------------
def admin_view_org_donationreq(request):

    if request.method == 'POST':
        search = request.POST.get('search', '')
        res = charity_request.objects.filter(
            ORGANIZATION__organizationname__icontains=search,
            status='pending'
        )
    else:
        res = charity_request.objects.filter(status='pending')

    return render(request, "admin/admin_view_donationrequest.html", {'data': res})


def admin_approve_donationrequest_get(request):

    r = charity_request.objects.filter(status='pending')

    return render(request, "admin/admin_approve_donationrequest.html", {'data': r})


def admin_approve_donationrequest_post(request, id):

    charity_request.objects.filter(id=id).update(status='approved')

    return HttpResponse(
        "<script>alert('Approved Successfully');window.location='/myapp/admin_view_org_donationreq/'</script>"
    )


def admin_reject_donationrequest_get(request):

    r = charity_request.objects.filter(status='rejected')

    return render(request, "admin/admin_reject_donationrequest.html", {'data': r})


def admin_reject_donationrequest_post(request, id):

    charity_request.objects.filter(id=id).update(status='rejected')

    return HttpResponse(
        "<script>alert('Rejected Successfully');window.location='/myapp/admin_view_org_donationreq/'</script>"
    )

#-----------------------------------organization---------------------

def organizationsignup_get(request):
    return render(request,"organization/orgsignup_index.html")

def organizationsignup_post(request):
    from datetime import datetime
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    fs = FileSystemStorage()

    logo_file = request.FILES['logo']
    logo_name = f"logo_{timestamp}_{logo_file.name}"
    logo_fn = fs.save(logo_name, logo_file)
    logo_path = fs.url(logo_fn)

    registration_certificate_file = request.FILES['registration_certificate']
    regcert_name = f"reg_cert_{timestamp}_{registration_certificate_file.name}"
    regcert_fn = fs.save(regcert_name, registration_certificate_file)
    regcert_path = fs.url(regcert_fn)

    id_proof_file = request.FILES['id_proof']
    idproof_name = f"id_proof_{timestamp}_{id_proof_file.name}"
    idproof_fn = fs.save(idproof_name, id_proof_file)
    idproof_path = fs.url(idproof_fn)

    Oraganization = request.POST['organization']
    org_type = request.POST['org_type']
    description = request.POST['description']
    registration_number = request.POST['registration_number']
    email = request.POST['email']
    phone = request.POST['phone']
    website = request.POST.get('website', '')
    address = request.POST['address']
    place = request.POST['place']
    district = request.POST['district']
    state = request.POST['state']
    pincode = request.POST['pincode']
    owner_name = request.POST['owner_name']
    password = request.POST['password']
    confirmpassword = request.POST['confirmpassword']

    if password == confirmpassword:
        lobj = login()
        lobj.username = email
        lobj.password = password
        lobj.type = 'pending'
        lobj.save()

        oobj = organization()
        oobj.logo = logo_path
        oobj.organizationname = Oraganization
        oobj.org_type = org_type
        oobj.description = description
        oobj.registration_number = registration_number
        oobj.registration_certificate = regcert_path
        oobj.email = email
        oobj.phone = phone
        oobj.website = website
        oobj.address = address
        oobj.place = place
        oobj.district = district
        oobj.state = state
        oobj.pincode = pincode
        oobj.owner_name = owner_name
        oobj.id_proof = idproof_path
        oobj.status = 'pending'
        oobj.LOGIN = lobj
        oobj.save()

        return HttpResponse('''<script>alert('Registred successfully,please wait for the confirmation');window.location='/myapp/login_get/'</script>''')
    else:
        return HttpResponse('''<script>alert('Password does not match');window.location='/myapp/organizationsignup_get/'</script>''')



def organization_viewprofile_get(request):
    lid = request.session.get('lid', '')
    if lid == "":
        return HttpResponse('''<script>alert("You are Logout...");window.location='/myapp/login_get/'</script>''')
    login_obj = login.objects.filter(id=lid, type='organization').first()
    if not login_obj:
        return HttpResponse('''<script>alert("You are not logged in as an organization.");window.location='/myapp/login_get/'</script>''')
    res = organization.objects.filter(LOGIN=login_obj).first()
    if not res:
        return HttpResponse('''<script>alert("Organization profile not found");window.location='/myapp/login_get/'</script>''')
    return render(request, "organization/organization_viewprofile.html", {'data': res})







def organization_editprofile_get(request):
    lid = request.session.get('lid', '')
    if lid == "":
        return HttpResponse('''<script>alert("You are Logout...");window.location='/myapp/login_get/'</script>''')
    login_obj = login.objects.filter(id=lid, type='organization').first()
    if not login_obj:
        return HttpResponse('''<script>alert("You are not logged in as an organization.");window.location='/myapp/login_get/'</script>''')
    res = organization.objects.filter(LOGIN=login_obj).first()
    if not res:
        return HttpResponse('''<script>alert("Organization profile not found");window.location='/myapp/login_get/'</script>''')
    return render(request, "organization/organization_editprofile.html", {'data': res})

def organization_editprofile_post(request):
    Oraganization = request.POST['organization']
    org_type = request.POST['org_type']
    description = request.POST['description']
    registration_number = request.POST['registration_number']
    email = request.POST['email']
    phone = request.POST['phone']
    website = request.POST.get('website', '')
    address = request.POST['address']
    place = request.POST['place']
    district = request.POST['district']
    state = request.POST['state']
    pincode = request.POST['pincode']
    owner_name = request.POST['owner_name']

    update_data = {
        'organizationname': Oraganization,
        'org_type': org_type,
        'description': description,
        'registration_number': registration_number,
        'email': email,
        'phone': phone,
        'website': website,
        'address': address,
        'place': place,
        'district': district,
        'state': state,
        'pincode': pincode,
        'owner_name': owner_name,
    }

    if 'logo' in request.FILES and request.FILES['logo']:
        Logo = request.FILES['logo']
        from datetime import datetime
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '_logo_' + Logo.name
        fs = FileSystemStorage()
        fn = fs.save(date, Logo)
        path = fs.url(date)
        update_data['logo'] = path

    if 'registration_certificate' in request.FILES and request.FILES['registration_certificate']:
        registration_certificate = request.FILES['registration_certificate']
        from datetime import datetime
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '_regcert_' + registration_certificate.name
        fs = FileSystemStorage()
        fn = fs.save(date, registration_certificate)
        path = fs.url(date)
        update_data['registration_certificate'] = path

    if 'id_proof' in request.FILES and request.FILES['id_proof']:
        id_proof = request.FILES['id_proof']
        from datetime import datetime
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '_idproof_' + id_proof.name
        fs = FileSystemStorage()
        fn = fs.save(date, id_proof)
        path = fs.url(date)
        update_data['id_proof'] = path

    organization.objects.filter(LOGIN=request.session['lid']).update(**update_data)
    return HttpResponse('''<script>alert('Successfully edited...');window.location='/myapp/organization_viewprofile_get/'</script>''')


def organization_changingpassword_get(request):
    return render(request,"organization/organization_changingpassword.html")
def organization_changingpassword_post(request):
    oldpassword = request.POST['oldpassword']
    newpassword = request.POST['newpassword']
    confirmpassword = request.POST['confirmpassword']
    lid = request.session['lid']
    lob = login.objects.get(id=lid)
    if lob.password == oldpassword:
        if newpassword == confirmpassword:
            lob.password = newpassword
            lob.save()
            return HttpResponse(
                '''<script>alert('Changing Successfull');window.location='/myapp/login_get/'</script>''')
        else:
            return HttpResponse(
                '''<script>alert('Password Mismatch');window.location='/myapp/organization_changingpassword_get/'</script>''')
    else:
        return HttpResponse(
            '''<script>alert('invalid');window.location='/myapp/organization_changingpassword_get/'</script>''')


def oraganizationhome_get(request):
    return render(request,"organization/org_index.html")

#############blockchain



def oraganization_add_donationrequest_get(request):
    return render(request,"organization/organization_add_donationrequest.html")

def organization_add_donation_post(request):
    amount = request.POST['donationamount']
    needdate = request.POST['requestdate']
    desc = request.POST['discription']
    purpose = request.POST['donationtitle']
    filename1 = request.FILES['document1']
    filename2 = request.FILES['document2']
    filename3 = request.FILES['document3']
    type = "request"

    from datetime import datetime
    from django.core.files.storage import FileSystemStorage
    from Myapp.models import charity_request, organization
    import json

    date = datetime.now().strftime('%Y%m%d-%H%M%S') + "d1.jpg"
    fs = FileSystemStorage()
    fs.save(date, filename1)
    path1 = fs.url(date)

    date = datetime.now().strftime('%Y%m%d-%H%M%S') + "d2.jpg"
    fs.save(date, filename2)
    path2 = fs.url(date)

    date = datetime.now().strftime('%Y%m%d-%H%M%S') + "d3.jpg"
    fs.save(date, filename3)
    path3 = fs.url(date)

    dates = datetime.now().strftime('%Y-%m-%d')

    # ✅ SAVE ALSO IN MYSQL DATABASE FIRST
    org = organization.objects.get(LOGIN_id=request.session['lid'])

    obj = charity_request()
    obj.date = dates
    obj.donation_amount = amount
    obj.request_date = needdate
    obj.donation_motive = purpose
    obj.discription = desc
    obj.document1 = path1
    obj.document2 = path2
    obj.document3 = path3
    obj.status = "pending"
    obj.ORGANIZATION = org
    obj.save()

    # Blockchain transaction
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)
        contract_abi = contract_json['abi']

    contract = web3.eth.contract(address=deployed_contract_addressa, abi=contract_abi)

    message2 = contract.functions.addTransaction(
        int(request.session['lid']),
        int(amount),
        str(purpose),
        str(desc),
        str(path1),
        str(dates),
        str(needdate),
        obj.id,  # Use the saved object id
        str(type),
        path2,
        path3
    ).transact({'from': web3.eth.accounts[0]})

    print("Saved status:", obj.status)  # ✅ ADD THIS LINE HERE

    return HttpResponse(
        "<script>alert('Successfully Added');window.location='/myapp/organiztionhome_get/'</script>"
    )

def org_view_donation_req(request):
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info
        contract_abi = contract_json['abi']  # get ABI

    contract = web3.eth.contract(address=deployed_contract_addressa, abi=contract_abi)

    blocknumber = web3.eth.block_number
    print(blocknumber)

    l = []

    for i in range(blocknumber, 0, -1):
        try:
            # get block
            block = web3.eth.get_block(i, full_transactions=True)

            for tx in block['transactions']:
                decoded_input = contract.decode_function_input(tx['input'])
                c = decoded_input[1]

                if c['typea'] == "request":
                    if c['lida'] == int(request.session['lid']):
                        l.append(c)

        except Exception as e:
            pass

    return render(request, "organization/organization_view_donationrequest.html", {'data': l})

def org_view_approved_own_donationreq(request):
    cc = organization.objects.get(LOGIN_id=request.session['lid'])
    approved_requests = charity_request.objects.filter(ORGANIZATION=cc, status='approved')
    l = []

    for req in approved_requests:
        amount_received = float(getamount(req.id))
        total_amount = float(req.donation_amount)
        balance = total_amount - amount_received
        l.append({
            'lida': request.session['lid'],
            'amounts': total_amount,
            'received': amount_received,
            'balance': balance,
            'purposea': req.donation_motive,
            'desc': req.discription,
            'filename1a': req.document1,
            'filename2a': req.document2,
            'filename3a': req.document3,
            'date_entrya': req.date.strftime('%Y-%m-%d') if hasattr(req.date, 'strftime') else req.date,
            'need_datea': req.request_date.strftime('%Y-%m-%d') if hasattr(req.request_date, 'strftime') else req.request_date,
            'policyida': req.id
        })

    return render(request, "organization/organization_view_approved_donationrequest.html", {'data': l})


def org_view_rejected_own_donationreq(request):
    cc = organization.objects.get(LOGIN_id=request.session['lid'])
    rejected_requests = charity_request.objects.filter(ORGANIZATION=cc, status='rejected')
    l = []

    for req in rejected_requests:
        l.append({
            'lida': request.session['lid'],
            'amounts': req.donation_amount,
            'purposea': req.donation_motive,
            'desc': req.discription,
            'filename1a': req.document1,
            'filename2a': req.document2,
            'filename3a': req.document3,
            'date_entrya': req.date.strftime('%Y-%m-%d') if hasattr(req.date, 'strftime') else req.date,
            'need_datea': req.request_date.strftime('%Y-%m-%d') if hasattr(req.request_date, 'strftime') else req.request_date,
            'policyida': req.id
        })

    return render(request, "organization/organization_view_rejected_donationrequest.html", {'data': l})





def org_add_expense_entry_get(request,id):
    return render(request,"organization/org_add_expense_entry.html",{'id':id})

from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from datetime import datetime
from Myapp.models import Expense
def org_add_expense_entry_post(request):
    dates = request.POST['date']
    amount = request.POST['amount']
    purpose = request.POST['purpose']
    requestid = request.POST['id']
    file = request.FILES.get('file')
    fs = FileSystemStorage()

    filename = datetime.now().strftime('%Y%m%d-%H%M%S') + file.name
    fn = fs.save(filename, file)
    path = fs.url(fn)

    e = Expense()
    e.date = dates
    e.amount = amount
    e.purpose = purpose
    e.file = path
    e.CHARITY_REQUEST_id = requestid
    e.save()
    return HttpResponse("<script>alert('Successfully Added');window.location='/myapp/org_view_approved_own_donationreq/'</script>")

def org_view_expense_get(request,id):
   l = Expense.objects.filter(CHARITY_REQUEST_id=id)
   return render(request,"organization/org_view_expense.html",{'data':l})


def org_delete_expense_entry_get(request,id):
    Expense.objects.get(id=id).delete()
    return HttpResponse("<script>alert('Deleted..');window.location='/myapp/org_view_approved_own_donationreq/'</script>")


def org_edit_expense_entry_get(request,id):
    e = Expense.objects.get(id=id)
    request.session['rid'] = e.CHARITY_REQUEST_id
    return render(request,"organization/org_edit_expense_entry.html",{'data':e})

def org_edit_expense_entry_post(request):
    date = request.POST['date']
    amount = request.POST['amount']
    purpose = request.POST['purpose']

    rid = request.session['rid']
    exid = request.POST['id']

    e = Expense.objects.get(id=exid)
    e.date = date
    e.amount = amount
    e.purpose = purpose
    e.save()

    return HttpResponse("<script>alert('Successfully Updated');window.location='/myapp/org_view_expense_get/"+str(rid)+"'</script>")

from django.shortcuts import render
from web3 import Web3
import json
from .models import organization, Reqstatus

def org_approve_donation_request(request, id):
    var = Reqstatus()
    var.policyid = id
    var.status = 'approved'
    var.save()

    return HttpResponse('''<script>alert('successfully approved donation request...');window.location='/myapp/admin_view_org_donationreq/'</script>''')



def org_reject_donation_request(request, id):
    var = Reqstatus()
    var.policyid = id
    var.status = 'rejected'
    var.save()
    return HttpResponse('''<script>alert(' donation request successfully rejected...');window.location='/myapp/admin_view_org_donationreq/'</script>''')








def view_approved_org_donationreq(request):
    approved_requests = charity_request.objects.filter(status='approved').select_related('ORGANIZATION')
    l = []

    for req in approved_requests:
        org = req.ORGANIZATION
        l.append({
            'lida': org.LOGIN_id,
            'amounts': req.donation_amount,
            'purposea': req.donation_motive,
            'desc': req.discription,
            'id': req.id,
            'filename1a': req.document1,
            'filename2a': req.document2,
            'filename3a': req.document3,
            'date_entrya': req.date.strftime('%Y-%m-%d') if hasattr(req.date, 'strftime') else req.date,
            'need_datea': req.request_date.strftime('%Y-%m-%d') if hasattr(req.request_date, 'strftime') else req.request_date,
            'name': org.organizationname,
            'logo': org.logo,
            'address': getattr(org, 'address', ''),
            'email': org.email,
            'phone': org.phone,
            'place': org.place,
            'district': org.district,
            'state': org.state,
            'pincode': org.pincode,
            'status': org.status,
            'policyida': req.id
        })

    return render(request, "admin/admin_approve_donationrequest.html", {'data': l})












def view_rejected_org_donationreq(request):
    rejected_requests = charity_request.objects.filter(status='rejected').select_related('ORGANIZATION')
    l = []

    for req in rejected_requests:
        org = req.ORGANIZATION
        l.append({
            'lida': org.LOGIN_id,
            'amounts': req.donation_amount,
            'purposea': req.donation_motive,
            'desc': req.discription,
            'filename1a': req.document1,
            'filename2a': req.document2,
            'filename3a': req.document3,
            'date_entrya': req.date.strftime('%Y-%m-%d') if hasattr(req.date, 'strftime') else req.date,
            'need_datea': req.request_date.strftime('%Y-%m-%d') if hasattr(req.request_date, 'strftime') else req.request_date,
            'name': org.organizationname,
            'logo': org.logo,
            'address': getattr(org, 'address', ''),
            'email': org.email,
            'phone': org.phone,
            'place': org.place,
            'district': org.district,
            'state': org.state,
            'pincode': org.pincode,
            'status': org.status,
            'policyida': req.id
        })

    return render(request, "admin/admin_reject_donationrequest.html", {'data': l})








def oraganization_add_donationrequest_post(request):
    donatoin_title=request.POST['donationtitle']
    discription=request.POST['description']
    donation_amount=request.POST['donationamount']
    request_date=request.POST['requestdate']
    # documents=request.FILES['documents']
    from datetime import datetime
    date = datetime.now().strftime('%Y%m%d-%H%M%S') + '.jpg'
    documents = request.FILES['documents']
    fs = FileSystemStorage()
    fn = fs.save(date,documents)
    path = fs.url(date)
    oad=charity_request()
    date2=datetime.now().strftime('%Y-%m-%d')
    oad.date=date2
    oad.donation_amount=donation_amount
    oad.request_date=request_date
    oad.donation_motive=donatoin_title
    oad.discription=discription
    oad.documents=path
    oad.status="pending"
    cc=organization.objects.get(LOGIN=request.session['lid'])
    oad.ORGANIZATION=cc
    oad.save()
    return HttpResponse('''<script>alert('Request Added....!!');window.location='/myapp/oraganization_add_donationrequest_post/'</script>''')

def organization_view_donationrequest_get(request):
    cc=organization.objects.get(LOGIN=request.session['lid'])
    r=charity_request.objects.filter(ORGANIZATION=cc)
    return render(request,"organization/organization_view_donationrequest.html",{'data':r})
def organization_edit_donationrequest_get(request,id):
    uobj = charity_request.objects.get(pk=id)
    return render(request, "organization/organization_edit_donationrequest.html", {'data': uobj})
def organization_edit_donationrequest_post(request):
    Title=request.POST['donation_motive']
    Description=request.POST['discription']
    Amount=request.POST['donation_amount']
    Request_Date=request.POST['request_date']
    Documents=request.POST['documents']
    return HttpResponse('''<script>alert('Successfully Edited...!');window.location='/myapp/organization_view_donationrequest_get/'</script>''')

def organization_delete_donationrequest_get(request,did):
    dob=charity_request.objects.get(id=did).delete()
    return HttpResponse('''<script>alert('Successfully Deleted...!');window.location='/myapp/organization_view_donationrequest_get/'</script>''')


#-------------------------------user-----------------------------------------

def usersignup_get(request):
    return render(request,"user/signupindex.html")
def usersignup_post(request):

    name = request.POST['name']
    dob = request.POST['dob']
    gender = request.POST['radio']
    email = request.POST['email']
    phone = request.POST['phone']
    housename = request.POST['housename']
    place = request.POST['place']
    district = request.POST['district']
    state = request.POST['state']
    pincode = request.POST['pincode']
    id_type = request.POST['id_type']
    id_number = request.POST['id_number']
    wallet_address = request.POST.get('wallet_address', '')
    password = request.POST['password']
    confirmpassword = request.POST['confirmpassword']

    from datetime import datetime
    date = datetime.now().strftime('%Y%m%d-%H%M%S') + '.jpg'
    photo = request.FILES['photo']
    id_proof_file = request.FILES.get('id_proof')
    fs = FileSystemStorage()
    fn = fs.save(date, photo)
    path = fs.url(date)
    id_proof_path = None
    if id_proof_file:
        id_date = datetime.now().strftime('%Y%m%d-%H%M%S-id') + '.' + id_proof_file.name.split('.')[-1]
        id_fn = fs.save(id_date, id_proof_file)
        id_proof_path = fs.url(id_date)

    # server-side email format validation
    try:
        validate_email(email)
    except ValidationError:
        return HttpResponse(
            '''<script>alert('Invalid email format');window.location='/myapp/usersignup_get/'</script>''')

    # check if email/username already exists
    if login.objects.filter(username=email).exists() or user.objects.filter(email=email).exists():
        return HttpResponse(
            '''<script>alert('Email is already registered');window.location='/myapp/usersignup_get/'</script>''')

    if password == confirmpassword:
        lobj = login()
        lobj.username = email
        lobj.password = password
        lobj.type = 'user'
        lobj.save()

        uobj = user()
        uobj.photo = path
        uobj.name = name
        uobj.dob = dob
        uobj.gender = gender
        uobj.email = email
        uobj.phone = phone
        uobj.housename = housename
        uobj.place = place
        uobj.district = district
        uobj.state = state
        uobj.pincode = pincode
        uobj.id_type = id_type
        uobj.id_number = id_number
        uobj.id_proof = id_proof_path
        uobj.wallet_address = wallet_address
        uobj.LOGIN = lobj
        uobj.save()
        return HttpResponse(
            '''<script>alert('Registred Successfully...');window.location='/myapp/login_get/'</script>''')
    else:
        return HttpResponse(
            '''<script>alert('Password does not match');window.location='/myapp/usersignup_get/'</script>''')


def usersent_complaint_get(request):
    return render(request, "user/usersent_complaint.html")


#def usersent_complaint_post(request):
   # fromdate = request.POST['from']
    #todate = request.POST['to']
   # r = complaint.objects.filter(date__range=[fromdate, todate])
   # return render(request, "user/usersent_complaint.html", {'data': r})

def usersent_complaint_post(request):
    comp=request.POST['complaint']
    from datetime import datetime
    date=datetime.now()
    cc=user.objects.get(LOGIN=request.session['lid'])
    cobj=complaint()
    cobj.date=date
    cobj.complaint=comp
    cobj.USER=cc
    cobj.status='pending'
    cobj.reply='pending'
    cobj.save()
    return HttpResponse(
        '''<script>alert('complaint sended');window.location='/myapp/usersent_complaint_get/'</script>''')

def userchange_password_get(request):
    return render(request,"user/userchange_password.html")

def userchange_password_post(request):
    oldpassword = request.POST['oldpassword']
    newpassword = request.POST['newpassword']
    confirmpassword = request.POST['confirmpassword']
    lid = request.session['lid']
    lob = login.objects.get(id=lid)
    if lob.password == oldpassword:
        if newpassword == confirmpassword:
            lob.password = newpassword
            lob.save()
            return HttpResponse(
                '''<script>alert('Changing Successfull');window.location='/myapp/login_get/'</script>''')
        else:
            return HttpResponse(
                '''<script>alert('Password Mismatch');window.location='/myapp/userchange_password_get/'</script>''')
    else:
        return HttpResponse(
            '''<script>alert('invalid');window.location='/myapp/userchange_password_get/'</script>''')


def user_viewreply_get(request):
    cc=user.objects.get(LOGIN=request.session['lid'])
    vobj=complaint.objects.filter(USER=cc)
    return render(request,"user/user_viewreply.html",{'data':vobj})

def user_viewreply_post(request):
    fdate=request.POST['fromdate']
    tdate=request.POST['todate']
    cc = user.objects.get(LOGIN=request.session['lid'])
    vobj = complaint.objects.filter(USER=cc,date__range=[fdate,tdate])
    return render(request, "user/user_viewreply.html", {'data': vobj})


def user_viewprofile_get(request):
    uobj=user.objects.get(LOGIN=request.session['lid'])
    return render(request,"user/user_viewprofile.html",{'data':uobj})


def user_editprofile_get(request):
    uobj = user.objects.get(LOGIN=request.session['lid'])
    return render(request,"user/user_editprofile.html",{'data':uobj})

def user_editprofile_post(request):
    photo_file = request.FILES.get('photo')
    id_proof_file = request.FILES.get('id_proof')
    name = request.POST['name']
    dob = request.POST['dob']
    gender = request.POST['radio']
    email = request.POST['email']
    phone = request.POST['phone']
    housename = request.POST['housename']
    place = request.POST['place']
    district = request.POST['district']
    state = request.POST['state']
    pincode = request.POST['pincode']
    id_type = request.POST['id_type']
    id_number = request.POST['id_number']
    wallet_address = request.POST.get('wallet_address', '')

    update_data = {
        'name': name,
        'dob': dob,
        'gender': gender,
        'email': email,
        'phone': phone,
        'housename': housename,
        'place': place,
        'district': district,
        'state': state,
        'pincode': pincode,
        'id_type': id_type,
        'id_number': id_number,
        'wallet_address': wallet_address,
    }

    fs = FileSystemStorage()
    if photo_file:
        from datetime import datetime
        date = datetime.now().strftime('%Y%m%d-%H%M%S') + '.jpg'
        fn = fs.save(date, photo_file)
        path = fs.url(date)
        update_data['photo'] = path

    if id_proof_file:
        from datetime import datetime
        id_date = datetime.now().strftime('%Y%m%d-%H%M%S-id') + '.' + id_proof_file.name.split('.')[-1]
        id_fn = fs.save(id_date, id_proof_file)
        update_data['id_proof'] = fs.url(id_date)

    user.objects.filter(LOGIN=request.session['lid']).update(**update_data)
    return HttpResponse(
        '''<script>alert('Successfully edited...');window.location='/myapp/user_viewprofile_get/'</script>''')
def user_view_donationrequest_get(request):
    r = charity_request.objects.filter(status="approve")
    return render(request, "user/user_view_donationrequest.html", {'data': r})

def user_donate_get(request,id,balance):
    return render(request,"user/user_donate.html",{'id':id,'balance':balance})





def user_donate_post(request):
    # paymenttype = request.POST['pay']
    Account = request.POST['account']
    Key=request.POST['key']
    Amount=request.POST['amount']
    pid = request.POST['pid']
    from datetime import datetime
    privatekey = request.POST['private']

    types = "donate"
    from datetime import datetime
    date = datetime.now().strftime('%Y-%m-%d')


    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
        print(contract_abi)
    contract = web3.eth.contract(address=deployed_contract_addressa, abi=contract_abi)
    blocknumber = web3.eth.block_number

    #
    # try:

    pay(acc1=Amount,prvkey=privatekey,amount=Amount)

    message2 = contract.functions.addDonation(
                    int(request.session['lid']), int(pid), str(Account), int(Amount),
                    str(date), str(types), str(Key)).transact({'from': web3.eth.accounts[0]})

    return HttpResponse('''<script>alert('Donation Done....');window.location='/myapp/userhome_get/'</script>''')

    # except Exception as e:
    #     print(e)
    #     return HttpResponse('''<script>alert('Donation Not....');window.location='/myapp/userhome_get/'</script>''')





def user_donate_post(request):
    try:
        # paymenttype = request.POST['pay']
        Account = request.POST['account']
        Key = request.POST['key']
        Amount = request.POST['amount']
        pid = request.POST['pid']
        from datetime import datetime
        privatekey = request.POST['private']

        types = "donate"
        date = datetime.now().strftime('%Y-%m-%d')

        with open(compiled_contract_path) as file:
            contract_json = json.load(file)
            contract_abi = contract_json['abi']

        contract = web3.eth.contract(address=deployed_contract_addressa, abi=contract_abi)
        blocknumber = web3.eth.getBlock()



        if int(Amount) > Amount:
            return HttpResponse('''<script>alert('Donation amount exceeds required amount.');window.location='/myapp/userhome_get/'</script>''')

        # Attempt the donation transaction
        pay(acc1=Amount, prvkey=privatekey, amount=Amount)

        message2 = contract.functions.addDonation(
                        int(request.session['lid']), int(pid), str(Account), int(Amount),
                        str(date), str(types), str(Key)).transact({'from': web3.eth.accounts[0]})

        return HttpResponse('''<script>alert('Donation Done....');window.location='/myapp/userhome_get/'</script>''')

    except Exception as e:
        print(e)
        return HttpResponse('''<script>alert('Donation Not....');window.location='/myapp/userhome_get/'</script>''')




def getamount(id):
    """Get total donation amount for a charity request from database"""
    try:
        donations = Donation.objects.filter(CHARITY_REQUEST_id=id)
        total_amount = sum(float(d.amount) for d in donations)
        return str(total_amount)
    except Exception as e:
        print(f"Error in getamount: {e}")
        return "0"


def user_transaction_history_get(request):
    if request.session.get('lid', '') == "":
        return HttpResponse('''<script>alert("You are Logout...");window.location='/myapp/login_get/'</script>''')

    try:
        current_user = user.objects.get(LOGIN_id=request.session['lid'])
    except user.DoesNotExist:
        return HttpResponse('''<script>alert("User not found");window.location='/myapp/login_get/'</script>''')

    donations = Donation.objects.filter(USER=current_user).select_related('CHARITY_REQUEST__ORGANIZATION')
    l = []

    for donation in donations:
        charity_req = donation.CHARITY_REQUEST
        org = charity_req.ORGANIZATION
        l.append({
            'date': donation.date.strftime('%Y-%m-%d') if hasattr(donation.date, 'strftime') else donation.date,
            'amount': donation.amount,
            'transaction_hash': donation.transaction_hash,
            'address': donation.address,
            'request_title': charity_req.donation_motive,
            'request_amount': charity_req.donation_amount,
            'request_date': charity_req.request_date.strftime('%Y-%m-%d') if hasattr(charity_req.request_date, 'strftime') else charity_req.request_date,
            'request_status': charity_req.status,
            'request_description': charity_req.discription,
            'organization_name': org.organizationname,
            'organization_email': org.email,
            'organization_phone': org.phone,
        })

    return render(request, 'user/user_transaction_history.html', {'data': l})

#
# def user_donate_post(request):
#     Account = request.POST['account']
#     Key = request.POST['key']
#     Amount = float(request.POST['amount'])  # Convert amount to float
#     pid = request.POST['pid']
#     types = "donate"
#     from datetime import datetime
#     date = datetime.now().strftime('%Y-%m-%d')
#
#     specified_amount = 100.0  # Replace with the specified amount
#
#     if Amount < specified_amount:
#         with open(compiled_contract_path) as file:
#             contract_json = json.load(file)
#             contract_abi = contract_json['abi']
#             print(contract_abi)
#
#         contract = web3.eth.contract(address=deployed_contract_addressa, abi=contract_abi)
#         blocknumber = web3.eth.block_number
#
#         message2 = contract.functions.addDonation(
#             int(request.session['lid']), int(pid), str(Account), int(Amount),
#             str(date), str(types), str(Key)
#         ).transact()
#
#         return HttpResponse('''<script>alert('Donation Done....');window.location='/myapp/userhome_get/'</script>''')
#     else:
#         return HttpResponse(
#             '''<script>alert('Amount must be lower than the specified amount.');window.location='/myapp/userhome_get/'</script>''')
#
#
#
# def user_donate_post(request):
#     Account=request.POST['account']
#     Key=request.POST['key']
#     Amount=request.POST['amount']
#     pid = request.POST['pid']
#     types = "donate"
#     from datetime import datetime
#     date = datetime.now().strftime('%Y-%m-%d')
#
#     with open(compiled_contract_path) as file:
#         contract_json = json.load(file)  # load contract info as JSON
#         contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
#         print(contract_abi)
#     contract = web3.eth.contract(address=deployed_contract_addressa, abi=contract_abi)
#     blocknumber = web3.eth.block_number
#
#     message2 = contract.functions.addDonation(int(request.session['lid']), int(pid), str(Account), int(Amount),
#                                               str(date), str(types),str(Key)).transact()
#
#     return HttpResponse('''<script>alert('Donation Done....');window.location='/myapp/userhome_get/'</script>''')
#



def user_org_view_donation_req(request):
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)
        contract_abi = contract_json['abi']

    contract = web3.eth.contract(address=deployed_contract_addressa, abi=contract_abi)

    blocknumber = web3.eth.block_number
    print(blocknumber)

    l = []

    for i in range(blocknumber, 0, -1):

        amnt = 0.0

        # ✅ FIX 1: Correct web3 method
        try:
            a = web3.eth.get_transaction_by_block(i, 0)
        except Exception as e:
            print("Block error:", e)
            continue

        try:
            decoded_input = contract.decode_function_input(a['input'])
            c = decoded_input[1]

            if c['typea'] == "request":

                policyida = c['policyida']

                s = Reqstatus.objects.filter(policyid=policyida)

                # ✅ FIX 2: check only if exists
                if s.exists():
                    s = s[0]

                    cid = c['lida']
                    org = organization.objects.get(LOGIN_id=cid)

                    try:
                        dd = decoded_input[1]
                        amnt = getamount(dd['policyida'])
                        totamamount = float(dd['amounts'])

                        l.append({
                            'lida': c['lida'],
                            'amounts': c['amounts'],
                            'purposea': c['purposea'],
                            'desc': c['desc'],
                            'filename1a': c['filename1a'],
                            'filename2a': c['filename2a'],
                            'filename3a': c['filename3a'],
                            'date_entrya': c['date_entrya'],
                            'need_datea': c['need_datea'],

                            # ✅ FIX 3: dynamic status (NO hardcoding)
                            'status': s.status,

                            'amnt': amnt,
                            'balance': totamamount - float(amnt),

                            'organizationname': org.organizationname,
                            'logo': org.logo,
                            'address': getattr(org, 'address', ''),
                            'place': org.place,
                            'district': org.district,
                            'state': org.state,
                            'pincode': org.pincode,
                            'email': org.email,
                            'phone': org.phone,
                            'policyida': c['policyida']
                        })

                    except Exception as inner_error:
                        print("Inner error:", inner_error)
                        continue

        except Exception as decode_error:
            print('Decode error:', decode_error)
            continue

    return render(request, "user/user_view_donationrequest.html", {'data': l})





def user_view_donationreq_approved(request):
    if request.session.get('lid', '') == "":
        return HttpResponse('''<script>alert("You are Logout...");window.location='/myapp/login/'</script>''')

    approved_requests = charity_request.objects.filter(status='approved').select_related('ORGANIZATION')
    l = []

    for req in approved_requests:
        org = req.ORGANIZATION
        amount_received = float(getamount(req.id))
        total_amount = float(req.donation_amount)
        l.append({
            'data': {
                'date_entrya': req.date.strftime('%Y-%m-%d') if hasattr(req.date, 'strftime') else req.date,
                'purposea': req.donation_motive,
                'need_datea': req.request_date.strftime('%Y-%m-%d') if hasattr(req.request_date, 'strftime') else req.request_date,
                'amounts': req.donation_amount,
                'desc': req.discription,
                'filenamea': req.document1,
                'policyida': req.id
            }, 
            'organizationname': org.organizationname,
            'logo': org.logo,
            'address': getattr(org, 'address', ''),
            'place': org.place,
            'district': org.district,
            'state': org.state,
            'pincode': org.pincode,
            'email': org.email,
            'phone': org.phone,
            'amnt': amount_received,
            'balance': total_amount - amount_received,
            'policyida': req.id
        })

    return render(request, "user/user_view_donationrequest.html", {'data': l})




def userhome_get(request):
    return render(request,"user/userindex.html")



def admin_view_user_donation(request):
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_addressa, abi=contract_abi)
    blocknumber = web3.eth.block_number
    print(blocknumber)
    l1 = []
    for i in range(blocknumber, 0, -1):
        try:
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            c = decoded_input[1]
            if c['typea'] == "request":
                # vol = volunteer.objects.filter(LOGIN_id=c['lida'])
                l1.append({'lida': c['lida'], 'amounts': c['amounts'], 'purposea': c['purposea'], 'desc': c['desc'],
                           'filename1a': c['filename1a'],'filename2a': c['filename2a'],'filename3a': c['filename3a'], 'date_entrya': c['date_entrya'], 'need_datea': c['need_datea'],
                           'policyida': c['policyida']})
        except:
            pass


    l = []
    for i in range(blocknumber, 0, -1):
        try:
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            print(decoded_input[1])
            c = decoded_input[1]
            if c['typea'] == "donate":
                if c['loginidb'] != int(request.session['lid']):
                    res = Reqstatus.objects.filter(policyid=c['policyidb'])
                    if res.exists():
                        for k in l1:
                            if c['policyidb'] == k['policyida']:

                                use = user.objects.get(LOGIN_id=c['loginidb'])

                                l.append({'loginidb': c['loginidb'], 'amountb': c['amountb'], 'addressb': c['addressb'],
                                          'dateb': c['dateb'], 'policyidb': c['policyidb'], 'amounts': k['amounts'],
                                          'purposea': k['purposea'], 'desc': k['desc'], 'filename1a': k['filename1a'],'filename2a': k['filename2a'],'filename3a': k['filename3a'],
                                          'date_entrya': k['date_entrya'], 'need_datea': k['need_datea'],'name':use.name,'email':use.email,'place':use.place,'phone':use.phone})
        except:
            pass

    return render(request,"admin/view_user_donation.html",{'data':l})




###################33bc





def user_add_donation(request,id,balance):
    return render(request,"user/user_donate.html",{'id':id,'balance':balance})



def pay(acc1,prvkey,amount):
    blockchain_address = "http://127.0.0.1:7545"
    web3 = Web3(HTTPProvider(blockchain_address))
    if not web3.is_connected():
        raise RuntimeError('Blockchain node is not connected.')

    acc1 = Web3.to_checksum_address(acc1)
    acc2 = Web3.to_checksum_address("0xe1dE00418c5AB75aA33ae540638F791F79Bcb405")
    value_wei = Web3.to_wei(amount, 'ether')
    gas_limit = 21000
    gas_price = web3.eth.gas_price or Web3.to_wei('1', 'gwei')

    balance = web3.eth.get_balance(acc1)
    required = value_wei + gas_limit * gas_price
    if balance < required:
        current_balance = Web3.from_wei(balance, 'ether')
        req_balance = Web3.from_wei(required, 'ether')
        raise ValueError(f'Insufficient funds. Balance {current_balance} ETH, required {req_balance} ETH.')

    nonce = web3.eth.get_transaction_count(acc1)

    tx = {
        'nonce': nonce,
        'to': acc2,
        'value': value_wei,
        'gas': gas_limit,
        'gasPrice': gas_price
    }
    signedtx = web3.eth.account.sign_transaction(tx, prvkey)
    hashx = web3.eth.send_raw_transaction(signedtx.raw_transaction)
    print(Web3.to_hex(hashx))
    return hashx


def user_add_donation_post(request):
    amount=request.POST['amnt']
    address=request.POST['add']
    pid=request.POST['pid']
    privatekey=request.POST['private']
    types = "donate"
    date = datetime.now().strftime('%Y-%m-%d')

    print(f"\n=== DONATION STARTED ===")
    print(f"Amount: {amount}, Address: {address}, PID: {pid}, User Session ID: {request.session.get('lid')}")

    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_addressa, abi=contract_abi)

    try:
        pay(acc1=address,prvkey=privatekey,amount=amount)
        print(f"Payment sent successfully")
    except Exception as e:
        print(f"Payment failed: {e}")
        return HttpResponse('''<script>alert("Donation failed: ''' + str(e) + '''");window.history.back();</script>''')

    transaction_hash = ''
    try:
        message2 = contract.functions.addDonation(int(request.session['lid']), int(pid), str(address), int(amount),
                                                     str(date), str(privatekey), str(types)).transact({'from': Web3.to_checksum_address(address)})
        transaction_hash = Web3.to_hex(message2) if message2 else ''
        print(f"Contract transaction sent: {transaction_hash}")
    except Exception as contract_error:
        print(f"Contract call error: {contract_error}")
        import traceback
        traceback.print_exc()

    # Save donation to database
    print(f"\nAttempting to save donation to database...")
    print(f"  CHARITY_REQUEST_id: {pid}")
    print(f"  session lid (login_id): {request.session.get('lid')}")
    print(f"  amount: {amount}")
    print(f"  date: {date}")
    print(f"  address: {address}")
    
    try:
        from Myapp.models import Donation, user as User
        
        # Get the user by LOGIN_id
        login_id = int(request.session['lid'])
        user_obj = User.objects.get(LOGIN_id=login_id)
        print(f"  Found user: ID {user_obj.id} for login ID {login_id}")
        
        donation_obj = Donation()
        donation_obj.CHARITY_REQUEST_id = int(pid)
        donation_obj.USER_id = user_obj.id  # Use the actual user ID
        donation_obj.amount = float(amount)
        donation_obj.date = datetime.now().date()
        donation_obj.address = str(address)
        donation_obj.transaction_hash = transaction_hash
        donation_obj.save()
        print(f"SUCCESS: Donation saved to database with ID {donation_obj.id}")
        print(f"=== DONATION COMPLETE ===\n")
    except Exception as db_error:
        print(f"ERROR saving donation: {db_error}")
        import traceback
        traceback.print_exc()
        return HttpResponse(f'''<script>alert("Error saving donation: {str(db_error)}");window.location='/myapp/userhome_get/'</script>''')

    return HttpResponse('''<script>alert("Success");window.location='/myapp/userhome_get/'</script>''')

    # except Exception as e :
    #     print(e)
    #     return HttpResponse('''<script>alert("Failed to pay. Please check your credentials");window.location='/myapp/userhome_get/'</script>''')


def user_view_donationrequest_approved(request):
    if request.session.get('lid', '') == "":
        return HttpResponse('''<script>alert("You are Logout...");window.location='/myapp/login/'</script>''')

    approved_requests = charity_request.objects.filter(status='approved').select_related('ORGANIZATION')
    l = []

    for req in approved_requests:
        org = req.ORGANIZATION
        amount_received = float(getamount(req.id)) if req.id else 0.0
        total_amount = float(req.donation_amount) if req.donation_amount else 0.0
        l.append({
            'data': {
                'date_entrya': req.date.strftime('%Y-%m-%d') if hasattr(req.date, 'strftime') else req.date,
                'need_datea': req.request_date.strftime('%Y-%m-%d') if hasattr(req.request_date, 'strftime') else req.request_date,
                'purposea': req.donation_motive,
                'desc': req.discription,
                'amounts': req.donation_amount,
                'filenamea': req.document1,
                'policyida': req.id,
            },
            'organisation': org,
            'status': 'approved',
            'amnt': amount_received,
            'balance': total_amount - amount_received,
            'id': req.id,
        })

    return render(request,"user/view_request_approved.html",{'data':l})


####################refunf








# def refundbalance(request,id):
def refundbalance(request, id=None):
    id = id or request.POST.get("id") or request.GET.get("id")
    if not id:
        return HttpResponse('''<script>alert("Refund request ID is missing. Please use the refund button from the donation page.");window.history.back();</script>''')
    
    print(f"\n=== REFUND PROCESS STARTED for Charity Request ID: {id} ===")
    
    try:
        # Get the charity request
        charity_req = charity_request.objects.get(id=id)
        totalneeded = float(charity_req.donation_amount)
        print(f"Total needed: {totalneeded}")
        
        # Check if any expenses have been added
        expenses = Expense.objects.filter(CHARITY_REQUEST_id=id)
        if not expenses.exists():
            print("No expenses found - refund not possible")
            return HttpResponse('''<script>alert("Refund is not possible because the expense is not added.");window.history.back();</script>''')
        
        # Calculate total donations from the Donation table
        from Myapp.models import Donation
        donations = Donation.objects.filter(CHARITY_REQUEST_id=id)
        total_donated = sum(float(d.amount) for d in donations)
        print(f"Total donated: {total_donated}")
        
        if total_donated <= 0:
            print("No donations found for refund")
            return HttpResponse('''<script>alert("No donations found for this request.");window.history.back();</script>''')
        
        # Calculate total expenses from the Expense table
        total_expenses = sum(float(e.amount) for e in expenses)
        print(f"Total expenses: {total_expenses}")
        
        # Calculate remaining balance to refund
        remaining_balance = total_donated - total_expenses
        print(f"Remaining balance for refund: {remaining_balance}")
        
        if remaining_balance <= 0:
            print("No remaining balance to refund")
            return HttpResponse('''<script>alert("No balance to refund");window.history.back();</script>''')
        
        # Create refunds proportionally for each donor
        from datetime import datetime
        total_refunded = 0
        
        for donation in donations:
            if total_donated > 0:
                # Calculate this donor's proportional refund
                donor_proportion = float(donation.amount) / total_donated
                refund_amount = donor_proportion * remaining_balance
                
                # Create refund record
                refund_obj = Refund()
                refund_obj.USER = donation.USER
                refund_obj.amount = refund_amount
                refund_obj.date = datetime.now()
                refund_obj.save()
                
                total_refunded += refund_amount
                print(f"Created refund for user {donation.USER.id}: {refund_amount}")
        
        print(f"Total refunds created: {total_refunded}")
        print("=== REFUND PROCESS COMPLETED ===\n")
        
        return HttpResponse('''<script>alert("Refunds processed successfully");window.location='/myapp/userhome_get/'</script>''')
        
    except charity_request.DoesNotExist:
        print(f"Charity request {id} not found")
        return HttpResponse('''<script>alert("Charity request not found");window.history.back();</script>''')
    except Exception as e:
        print(f"Error in refund process: {e}")
        import traceback
        traceback.print_exc()
        return HttpResponse(f'''<script>alert("Error: {str(e)}");window.history.back();</script>''')


def User_viewrefundbalance(request):
    res=Refund.objects.filter(USER__LOGIN_id=request.session['lid'])
    return render(request,"User/viewrefundbalance.html",{'data':res})


def admin_view_user_donations(request,id,amount):

    request.session["totalneeded"]= amount


    res=Expense.objects.filter(CHARITY_REQUEST_id= id)


    print(id,"-=======here")

    expensetotal=0

    for i in res:
        expensetotal= expensetotal+ int(i.amount)

    request.session['expensetotal']=expensetotal


    print("likhil", expensetotal)


    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    contract = web3.eth.contract(address=deployed_contract_addressa, abi=contract_abi)
    blocknumber = web3.eth.block_number
    print(blocknumber)
    l = []

    amount=0
    for i in range(blocknumber, 0, -1):
        try:
            a = web3.eth.get_transaction_by_block(i, 0)
            decoded_input = contract.decode_function_input(a['input'])
            c = decoded_input[1]
            print(c)

            if c['typea']=="donate":

                use = user.objects.filter(LOGIN_id=c['loginidb'])

                if use.exists():
                    use=use[0]

                    if str(c['policyidb'])==str(id):
                        # include blockchain transaction hash and sender wallet address
                        tx_hash = ''
                        wallet_addr = ''
                        try:
                            tx_hash = web3.toHex(a['hash']) if 'hash' in a else ''
                        except Exception:
                            try:
                                tx_hash = a['hash'].hex()
                            except Exception:
                                tx_hash = ''
                        try:
                            wallet_addr = a.get('from', '') if isinstance(a, dict) else getattr(a, 'from', '')
                        except Exception:
                            wallet_addr = ''

                        l.append({'donid': c['policyidb'], 'reqid': c['policyidb'], 'userid': c['loginidb'],
                                  'date': c['dateb'], 'amount': c['amountb'],
                                  'name': use.name, 'email': use.email, 'place': use.place, 'phone': use.phone,
                                  'txhash': tx_hash, 'wallet_address': wallet_addr
                                  })
                        amount=amount+ float(c['amountb'])
            # else:
            #     if str(c['policyida']) == str(id):
            #         # l.append({'donid': c['policyida'], 'reqid': c['policyida'], 'userid': c['lida'],
                    #           'date': c['date_entrya'], 'amount': c['amounts'],
                    #           'name': 'na', 'email': 'na', 'place': 'na', 'phone': 'na'
                    #
                    #           })

                    # amount = amount + float(c['amounts'])

        except:
            pass




    request.session['amount']=amount


    print("amount",amount)


    return render(request,"admin/userviewdonation.html",{'data':l, 'id':id})




def admin_view_expense_get(request,id):
   l=Expense.objects.filter(CHARITY_REQUEST_id=id)
   return render(request,"admin/org_view_expense.html",{'data':l})





def user_view_expense_get(request,id):
   l=Expense.objects.filter(CHARITY_REQUEST_id=id)
   return render(request,"user/org_view_expense.html",)

