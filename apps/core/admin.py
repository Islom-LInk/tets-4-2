from django.contrib import admin
from apps.core.models import SiteInfo
from django.shortcuts import render
# Register your models here.

admin.site.register(SiteInfo)

