import csv
import datetime
import pytz
import requests
import subprocess
import urllib
import uuid

from flask import redirect, render_template, session
from functools import wraps

# https://stackoverflow.com/questions/4138202/using-isdigit-for-floats
def isDigit(x):
    try:
        float(x)
        return True
    except ValueError:
        return False



def usd(value):
    """Format value as USD."""
    return f"${value:,.2f}"


    
def login_required(f):
    """
    Decorate routes to require login.

    http://flask.pocoo.org/docs/0.12/patterns/viewdecorators/
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)
    return decorated_function




'''https://blog.fixer.io/2023/07/04/currency-converter-in-python/'''
# Python program to convert the currency
# of one country to that of another country

# Import the modules needed
import requests

class Currency_convertor:
	# empty dict to store the conversion rates
	rates = {}
	def __init__(self, url):
		data = requests.get(url).json()

		# Extracting only the rates from the json data
		self.rates = data["rates"]

	# function to do a simple cross multiplication between
	# the amount and the conversion rates
	def convert(self, from_currency, to_currency, amount):
		initial_amount = amount
		if from_currency != 'EUR' :
			amount = amount / self.rates[from_currency]

		# limiting the precision to 2 decimal places
		amount = round(amount * self.rates[to_currency], 2)
		return('{} {} = {} {}'.format(initial_amount, from_currency, amount, to_currency))

if __name__ == "__main__":

    # YOUR_ACCESS_KEY = 'GET YOUR ACCESS KEY FROM fixer.io'
    url = str.__add__('http://data.fixer.io/api/latest?access_key=960edd11c69695bbf921715daf993e93')
    c = Currency_convertor(url)



currencies = {
        'AED'	: 'United Arab Emirates Dirham',
        'AFN'	: 'Afghan Afghani',
        'ALL'	: 'Albanian Lek',
        'AMD'	: 'Armenian Dram',
        'ANG'	: 'Netherlands Antillean Guilder',
        'AOA'	: 'Angolan Kwanza',
        'ARS'	: 'Argentine Peso',
        'AUD'	: 'Australian Dollar',
        'AWG'	: 'Aruban Florin',
        'AZN'	: 'Azerbaijani Manat',
        'BAM'	: 'Bosnia-Herzegovina Convertible Mark',
        'BBD'	: 'Barbadian Dollar',
        'BDT'	: 'Bangladeshi Taka',
        'BGN'	: 'Bulgarian Lev',
        'BHD'	: 'Bahraini Dinar',
        'BIF'	: 'Burundian Franc',
        'BMD'	: 'Bermudan Dollar',
        'BND'	: 'Brunei Dollar',
        'BOB'	: 'Bolivian Boliviano',
        'BRL'	: 'Brazilian Real',
        'BSD'	: 'Bahamian Dollar',
        'BTC'	: 'Bitcoin',
        'BTN'	: 'Bhutanese Ngultrum',
        'BWP'	: 'Botswanan Pula',
        'BYR'	: 'Belarusian Ruble',
        'BYN'	: 'New Belarusian Ruble',
        'BZD'	: 'Belize Dollar',
        'CAD'	: 'Canadian Dollar',
        'CDF'	: 'Congolese Franc',
        'CHF'	: 'Swiss Franc',
        'CLF'	: 'Chilean Unit of Account (UF)',
        'CLP'	: 'Chilean Peso',
        'CNY'	: 'Chinese Yuan',
        'COP'	: 'Colombian Peso',
        'CRC'	: 'Costa Rican Colón',
        'CUC'	: 'Cuban Convertible Peso',
        'CUP'	: 'Cuban Peso',
        'CVE'	: 'Cape Verdean Escudo',
        'CZK'	: 'Czech Republic Koruna',
        'DJF'	: 'Djiboutian Franc',
        'DKK'	: 'Danish Krone',
        'DOP'	: 'Dominican Peso',
        'DZD'	: 'Algerian Dinar',
        'EGP'	: 'Egyptian Pound',
        'ERN'	: 'Eritrean Nakfa',
        'ETB'	: 'Ethiopian Birr',
        'EUR'	: 'Euro',
        'FJD'	: 'Fijian Dollar',
        'FKP'	: 'Falkland Islands Pound',
        'GBP'	: 'British Pound Sterling',
        'GEL'	: 'Georgian Lari',
        'GGP'	: 'Guernsey Pound',
        'GHS'	: 'Ghanaian Cedi',
        'GIP'	: 'Gibraltar Pound',
        'GMD'	: 'Gambian Dalasi',
        'GNF'	: 'Guinean Franc',
        'GTQ'	: 'Guatemalan Quetzal',
        'GYD'	: 'Guyanaese Dollar',
        'HKD'	: 'Hong Kong Dollar',
        'HNL'	: 'Honduran Lempira',
        'HRK'	: 'Croatian Kuna',
        'HTG'	: 'Haitian Gourde',
        'HUF'	: 'Hungarian Forint',
        'IDR'	: 'Indonesian Rupiah',
        'ILS'	: 'Israeli New Sheqel',
        'IMP'	: 'Manx pound',
        'INR'	: 'Indian Rupee',
        'IQD'	: 'Iraqi Dinar',
        'IRR'	: 'Iranian Rial',
        'ISK'	: 'Icelandic Króna',
        'JEP'	: 'Jersey Pound',
        'JMD'	: 'Jamaican Dollar',
        'JOD'	: 'Jordanian Dinar',
        'JPY'	: 'Japanese Yen',
        'KES'	: 'Kenyan Shilling',
        'KGS'	: 'Kyrgystani Som',
        'KHR'	: 'Cambodian Riel',
        'KMF'	: 'Comorian Franc',
        'KPW'	: 'North Korean Won',
        'KRW'	: 'South Korean Won',
        'KWD'	: 'Kuwaiti Dinar',
        'KYD'	: 'Cayman Islands Dollar',
        'KZT'	: 'Kazakhstani Tenge',
        'LAK'	: 'Laotian Kip',
        'LBP'	: 'Lebanese Pound',
        'LKR'	: 'Sri Lankan Rupee',
        'LRD'	: 'Liberian Dollar',
        'LSL'	: 'Lesotho Loti',
        'LTL'	: 'Lithuanian Litas',
        'LVL'	: 'Latvian Lats',
        'LYD'	: 'Libyan Dinar',
        'MAD'	: 'Moroccan Dirham',
        'MDL'	: 'Moldovan Leu',
        'MGA'	: 'Malagasy Ariary',
        'MKD'	: 'Macedonian Denar',
        'MMK'	: 'Myanma Kyat',
        'MNT'	: 'Mongolian Tugrik',
        'MOP'	: 'Macanese Pataca',
        'MRO'	: 'Mauritanian Ouguiya',
        'MUR'	: 'Mauritian Rupee',
        'MVR'	: 'Maldivian Rufiyaa',
        'MWK'	: 'Malawian Kwacha',
        'MXN'	: 'Mexican Peso',
        'MYR'	: 'Malaysian Ringgit',
        'MZN'	: 'Mozambican Metical',
        'NAD'	: 'Namibian Dollar',
        'NGN'	: 'Nigerian Naira',
        'NIO'	: 'Nicaraguan Córdoba',
        'NOK'	: 'Norwegian Krone',
        'NPR'	: 'Nepalese Rupee',
        'NZD'	: 'New Zealand Dollar',
        'OMR'	: 'Omani Rial',
        'PAB'	: 'Panamanian Balboa',
        'PEN'	: 'Peruvian Nuevo Sol',
        'PGK'	: 'Papua New Guinean Kina',
        'PHP'	: 'Philippine Peso',
        'PKR'	: 'Pakistani Rupee',
        'PLN'	: 'Polish Zloty',
        'PYG'	: 'Paraguayan Guarani',
        'QAR'	: 'Qatari Rial',
        'RON'	: 'Romanian Leu',
        'RSD'	: 'Serbian Dinar',
        'RUB'	: 'Russian Ruble',
        'RWF'	: 'Rwandan Franc',
        'SAR'	: 'Saudi Riyal',
        'SBD'	: 'Solomon Islands Dollar',
        'SCR'	: 'Seychellois Rupee',
        'SDG'	: 'Sudanese Pound',
        'SEK'	: 'Swedish Krona',
        'SGD'	: 'Singapore Dollar',
        'SHP'	: 'Saint Helena Pound',
        'SLL'	: 'Sierra Leonean Leone',
        'SOS'	: 'Somali Shilling',
        'SRD'	: 'Surinamese Dollar',
        'STD'	: 'São Tomé and Príncipe Dobra',
        'SVC'	: 'Salvadoran Colón',
        'SYP'	: 'Syrian Pound',
        'SZL'	: 'Swazi Lilangeni',
        'THB'	: 'Thai Baht',
        'TJS'	: 'Tajikistani Somoni',
        'TMT'	: 'Turkmenistani Manat',
        'TND'	: 'Tunisian Dinar',
        'TOP'	: "Tongan Pa'anga",
        'TRY'	: 'Turkish Lira',
        'TTD'	: 'Trinidad and Tobago Dollar',
        'TWD'	: 'New Taiwan Dollar',
        'TZS'	: 'Tanzanian Shilling',
        'UAH'	: 'Ukrainian Hryvnia',
        'UGX'	: 'Ugandan Shilling',
        'USD'	: 'United States Dollar',
        'UYU'	: 'Uruguayan Peso',
        'UZS'	: 'Uzbekistan Som',
        'VEF'	: 'Venezuelan Bolívar Fuerte',
        'VND'	: 'Vietnamese Dong',
        'VUV'	: 'Vanuatu Vatu',
        'WST'	: 'Samoan Tala',
        'XAF'	: 'CFA Franc BEAC',
        'XAG'	: 'Silver (troy ounce)',
        'XAU'	: 'Gold (troy ounce)',
        'XCD'	: 'East Caribbean Dollar',
        'XDR'	: 'Special Drawing Rights',
        'XOF'	: 'CFA Franc BCEAO',
        'XPF'	: 'CFP Franc',
        'YER'	: 'Yemeni Rial',
        'ZAR'	: 'South African Rand',
        'ZMK'	: 'Zambian Kwacha (pre-2013)',
        'ZMW'	: 'Zambian Kwacha',
        'ZWL'	: 'Zimbabwean Dollar',
    }
