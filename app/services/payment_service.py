import os

from flask import json
from slickpay import InvoiceTransferMerchant

def create_invoice():
    invoiceMerchant = InvoiceTransferMerchant()
    data = {
        'amount': 10000,
        'name': "Lorem Ipsum",
        'phone': "000000000",
        'address': "Lorem Ipsum Address",
        'url': "https://my-website.com/thank-you-page",
        'items': [
            {
                "name": "Seller product",
                "price": 5000,
                "quantity": 2
            }
        ]
    }
    res = invoiceMerchant.createInvoice(data)
    return res