
from django.contrib import admin
from django.urls import path, include

from django.views.generic import RedirectView

from Myapp import views

urlpatterns = [

path('', RedirectView.as_view(url='login_get/', permanent=False)),

   path('login_get/',views.login_get),
   path('login_post/',views.login_post),

   path('admin_changingpassword_get/',views.admin_changingpassword_get),
   path('admin_complaintview_get/',views.admin_complaintview_get),
   path('admin_new_organizationview_get/',views.admin_new_organizationview_get),
   path('Admin_sentreply_get/<id>',views.Admin_sentreply_get),
   path('admin_viewuser_get/',views.admin_viewuser_get),
   path('adminviewapprovedorganization_get/',views.adminviewapprovedorganization_get),
   path('adminviewrejectedorganization_get/',views.adminviewrejectedorganization_get),
   path('admin_approve_donationrequest_get/',views.admin_approve_donationrequest_get),
   path('admin_approve_donationrequest_post/<id>',views.admin_approve_donationrequest_post),
   path('admin_reject_donationrequest_get/',views.admin_reject_donationrequest_get),
   path('admin_reject_donationrequest_post/<id>',views.admin_reject_donationrequest_post),

   path('adminhome_get/',views.adminhome_get),
   path('admin_view_user_donation/',views.admin_view_user_donation),


   path('admin_changingpassword_post/',views.admin_changingpassword_post),
   path('admin_new_organizationview_post/',views.admin_new_organizationview_post),

   path('approve_organization/<id>',views.approve_organization),
   path('reject_organization/<id>',views.reject_organization),

   path('admin_complaintview_post/',views.admin_complaintview_post),
   path('Admin_sentreply_post/',views.Admin_sentreply_post),
   path('admin_viewuser_post/',views.admin_viewuser_post),
   path('adminviewapprovedorganization_post/',views.adminviewapprovedorganization_post),
   path('adminviewrejectedorganization_post/',views.adminviewrejectedorganization_post),
   # path('admin_view_donationrequest_get/',views.admin_view_donationrequest_get),
   # path('admin_view_donationrequest_post/',views.admin_view_donationrequest_post),
   path('admin_view_org_donationreq/',views.admin_view_org_donationreq),

   path('view_approved_org_donationreq/',views.view_approved_org_donationreq),
   path('view_rejected_org_donationreq/',views.view_rejected_org_donationreq),
   path('org_approve_donation_request/<id>',views.org_approve_donation_request),
   path('org_reject_donation_request/<id>',views.org_reject_donation_request),
   path('organizationsignup_get/',views.organizationsignup_get),
   path('organizationsignup_post/',views.organizationsignup_post),
   path('organization_viewprofile_get/',views.organization_viewprofile_get),
   path('organization_editprofile_get/', views.organization_editprofile_get),
   path('organiztionhome_get/',views.oraganizationhome_get),
   path('organization_changingpassword_get/',views.organization_changingpassword_get),
   path('organization_changingpassword_post/',views.organization_changingpassword_post),
   path('organization_editprofile_post/', views.organization_editprofile_post),
   path('oraganization_add_donationrequest_get/',views.oraganization_add_donationrequest_get),
   path('organization_add_donation_post/',views.organization_add_donation_post),
   path('user_view_donationreq_approved/',views.user_view_donationreq_approved),
   path('org_view_donation_req/',views.org_view_donation_req),
   # path('oraganization_add_donationrequest_post/',views.oraganization_add_donationrequest_post),
   path('organization_view_donationrequest_get/',views.organization_view_donationrequest_get),
   path('organization_edit_donationrequest_get/<id>',views.organization_edit_donationrequest_get),
   path('organization_edit_donationrequest_post/',views.organization_edit_donationrequest_post),
   # path('organiztionhome_post/', views.oraganizationhome_get),
   path('organization_delete_donationrequest_get/<did>',views.organization_delete_donationrequest_get),
   path('org_view_donation_req',views.org_view_donation_req),
   path('org_view_rejected_own_donationreq/',views.org_view_rejected_own_donationreq),
   path('org_view_approved_own_donationreq/',views.org_view_approved_own_donationreq),
   path('org_add_expense_entry_get/<id>',views.org_add_expense_entry_get),
   path('org_add_expense_entry_post/',views.org_add_expense_entry_post),
   path('org_view_expense_get/<id>',views.org_view_expense_get),
   path('org_delete_expense_entry_get/<id>',views.org_delete_expense_entry_get),
   path('org_edit_expense_entry_get/<id>',views.org_edit_expense_entry_get),
   path('org_edit_expense_entry_post/',views.org_edit_expense_entry_post),


   path('usersignup_get/',views.usersignup_get),
   path('usersignup_post/',views.usersignup_post),
   path('usersent_complaint_get/',views.usersent_complaint_get),
   path('usersent_complaint_post/',views.usersent_complaint_post),
   path('userchange_password_get/',views.userchange_password_get),
   path('userchange_password_post/',views.userchange_password_post),
   path('user_viewreply_get/',views.user_viewreply_get),
   path('user_viewreply_post/',views.user_viewreply_post),
   path('user_viewprofile_get/',views.user_viewprofile_get),
   path('user_editprofile_get/',views.user_editprofile_get),
   path('user_editprofile_post/', views.user_editprofile_post),
   path('user_view_donationrequest_get/',views.user_view_donationrequest_get),
   path('user_donate_get/<id>/<balance>',views.user_donate_get),
   path('user_donate_post/',views.user_donate_post),
   path('userhome_get/',views.userhome_get),
   path('user_org_view_donation_req/',views.user_org_view_donation_req),



   path('user_add_donation/',views.user_add_donation),
   path('user_add_donation_post/',views.user_add_donation_post),
   path('user_view_donationrequest_approved/',views.user_view_donationrequest_approved),
   path('user_transaction_history_get/', views.user_transaction_history_get),

   # path('refundbalance/',views.refundbalance),
   path('refundbalance/',views.refundbalance),
   path('refundbalance/<int:id>/', views.refundbalance),
   path('User_viewrefundbalance/',views.User_viewrefundbalance),
   path('admin_view_user_donations/<id>/<amount>', views.admin_view_user_donations),


   path('admin_view_expense_get/<id>', views.admin_view_expense_get),
   path('user_view_expense_get/<id>', views.user_view_expense_get),

]


