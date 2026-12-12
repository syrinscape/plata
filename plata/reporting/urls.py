from django.urls import re_path as url

from plata.reporting import views


urlpatterns = [
    url(r'^product_xls/$', views.product_xls, name='plata_reporting_product_xls'),
    url(r'^invoice_pdf/(?P<order_id>\d+)/$', views.invoice_pdf, name='plata_reporting_invoice_pdf'),
    url(r'^packing_slip_pdf/(?P<order_id>\d+)/$', views.packing_slip_pdf, name='plata_reporting_packing_slip_pdf'),
]
