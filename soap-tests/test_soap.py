"""Isolated SOAP teaching service, not a production retail endpoint."""
import xml.etree.ElementTree as ET
from flask import Flask,request,Response
from app.main import calculate_discount
app=Flask(__name__)
@app.post("/soap")
def soap():
    try:
        root=ET.fromstring(request.data)
        value=root.find(".//{urn:retail}subtotal")
        discount=calculate_discount(int(value.text))
        return Response(f'<s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/"><s:Body><DiscountResponse xmlns="urn:retail"><discount>{discount}</discount></DiscountResponse></s:Body></s:Envelope>',mimetype="text/xml")
    except (ValueError,AttributeError,ET.ParseError):
        return Response('<s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/"><s:Body><s:Fault><faultcode>s:Client</faultcode><faultstring>Invalid subtotal</faultstring></s:Fault></s:Body></s:Envelope>',status=500,mimetype="text/xml")
def test_soap_discount():
    response=app.test_client().post("/soap",data='<s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/"><s:Body><subtotal xmlns="urn:retail">10000</subtotal></s:Body></s:Envelope>',content_type="text/xml")
    assert response.status_code==200
    assert ET.fromstring(response.data).find(".//{urn:retail}discount").text=="1000"
def test_soap_fault():
    assert app.test_client().post("/soap",data="invalid").status_code==500
