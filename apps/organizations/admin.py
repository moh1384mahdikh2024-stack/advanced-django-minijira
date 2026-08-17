from django.contrib import admin
from .models import Organization,OrganizationInvitation,MemberShip
# Register your models here.
admin.site.register(Organization)
@admin.register(OrganizationInvitation)
class OrganizationInvitationAdmin(admin.ModelAdmin):
    list_display = ['organization','email','status']
@admin.register(MemberShip)
class MemberShipAdmin(admin.ModelAdmin):
    list_display = ['organization','user','role']