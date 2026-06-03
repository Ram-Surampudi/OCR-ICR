
#add your api key
chat_gpt_api_key=""


#expried
open_router_api_key="" 


opeining= """{
  "Form Type" : "",
  "PPA ACCOUNT NO" : "",
  "PPA Member" : "",
  "Channel" : "",
  "Master A/C No" : "",
  "PARTICULARS OF APPLICANT" : {
    "Full Name": "",
    "Salutation": "",
    "NRIC No. (Malaysia)": "",
    "Passport No. (Foreigner)": "",
    "Country Of Issue": "",
    "Date of Birth": "",
    "Gender": "",
    "Place of Birth": "",
    "Age": "",
    "Marital": "",
    "Race": "",
    "Nationality": "",
    "Mother's Maiden Name": "",
    "Source Of Fund": "",
    "Source Of Wealth": "",
    "Are you residing outside Malaysia": "",
    "If yes, what reason(s) have provided for investing in Malaysia": "",
    "Employment Status": "",
    "Occupation": "",
    "Name of Employer/Business": "",
    "Office of Employer/Business": "",
    "Nature of Business": "",
    "Household Income": ""
  },

  "Correspondence Address and Contact Detalis" : {
    "Correspondence Address": "",
    "Postcode": "",
    "City": "",
    "State": "",
    "Country": "",
    "Tel": {
      "Mobile": "",
      "Home": "",
      "Office": ""
    },
    "Email Address": ""
  },

  "Current Residence Address": {
    "Residence Address" : "",
    "Postcode" : "",
    "City" : "",
    "State" : "",
    "Country" : ""
  },

  "Contribution Details" : {
    "Transaction Type" : "",
    "Contribution Type" : "",
    "Fund Allocation" : "",
    "Fund Name - Amount" : {
      "AIA PAM - GROWTH FUND" : 0,
      "AIA PAM - MODERATE FUND" : 0,
      "AIA PAM - CONSERVATIVE FUND" : 0,
      "AIA PAM - ISLAMIC MODERATE FUND" : 0,
      "AIA PAM - GLOBAL ISLAMIC GROWTH FUND" : 0,
      "AIA PAM - DYNAMIC ASIA EX-JAPAN FUND" : 0,
      "AIA PAM - DIVIDEND INCOME FUND" : 0
    }
  },

  "Payment Mode / Method" : {
    "Cheque / Bank Draft" : {
      "Payer Bank" : "",
      "Cheque No." : "",
      "Amount(RM)" : ""
    },
    "Telegraphic / Internet Banking Transfer" : {
      "Payer Bank" : "",
      "Ref No." : "",
      "Amount(RM)" : 0
    },
    "Direct Debit" : {
      "Direct Debit" : "",
      "Deduction Date" : "",
      "Payer Bank" : "",
      "Account No" : "",
      "Amount(RM)" : ""
    },
    "Transfer in Form" : {
      "Provider's Name": "",
      "Amount (RM) " : ""
    }
  },

  "PRS Customer DUE DILIGENCE" : {
    "If you are a Unit Holder, are you also the Payor / Contributor of the fund(s)?" : "",
    "Payor / Contributor Details" : {
      "Name of Payor" : "",
      "NRIC / Passport Number" : "",
      "Date of Birth" : "",
      "Gender" : "",
      "Nationality" : "",
      "Occupation" : "",
      "Contact No" : "",
      "E-mail Address" : "",
      "Payor / Contributor Correspondence Address" : "",
      "Relationship with Payor" : "",
      "Source of Fund" : "",
      "Source of Wealth" : "",
      "I, being the unit holder, hereby confirm that" : false,
      "Applicable for FOREIGN NATION ONLY" : {
        "Residing outside Malaysia" : "",
        "If yes, what reason(s) has / have been provided for investing in Malaysia" : ""
      }
    }
  },

  "Foreign Account Tax Compliance ACT Declaration" : {
    "US Person Declaration" : {
      "Are you a US Citizen": "",
      "Did you hold a US Permanent Resident Card (Green Card)": "",
      "Are you a US Resident": "",
      "US Person" : false,
      "Non Us Person" : true
    },
    "US Person Change of Circumstances" : {
      "I agree to notify APAM within thirty days of any change in my status at US Person for the purposes of US Federal Income Tax" : true
    },
    "FATCA Data Privacy Waiver" : {
      "APAM and its affiliates" : true
    }
  },

  "Common Reporting Standards - SELF Certification FORM" : {
    "Do you have any tax residency in country(ies) other than Malaysia" : ""
  },

  "Declaration and Signature" : {
    "Name (as per NRIC / Passport)" : "",
    "Date(DD/MM/YYYY)" : "",

    "PRS CONSULTANT USE" : {
      "Counsultant's Name" : "",
      "FIMM Consultant Code" : "",
      "Life Planner Code" : "",
      "Contact No" : ""
    },
    "For Office Use" : {
      "Date & Time Recieved": "",
      "Verified by & Date" : ""
    }
  },
  "PRS Client Consultant FORM" : {
    "Full Name" : "",
    "NRIC NO / Passport No" : "",
    "Vulnerable Client Assessment" : {
      "Disclosure by Client": "",
      "Assessment by PRS Consultant" : ""
    },
    "For Vulnerable Client Only" : {
      "I hereby Confirm that the information provided by me in this form is true and correct" : false,
      "I will bring a companion with me for my vulnerability assessment purposes" : false
    },
    "Understanding Your Needs And Risk Profile" : {
      "My age is" : "",
      "My household Income" : "",
      "I am a client who is" : "",
      "I have investment in" : "",
      "My Investment objective is to achieve" : "",
      "My Investment duration period is" : "",
      "Risk Tpye" : "",
      "Risk Scoring" : ""
    },
    "Acknowledgment for Client Only" : {
      "I have decided to invest in fund(s) that align with my risk scoring recommendation" : false,
      "I have decided to invest in fund(s) that do NOT align with my risk scoring recommendation" : true,
      "I Decline to provide certain information required for the 'Understanding your Needs and Risk profile'" : false
    },
    "Acknowledgment for PRS Consultant Only" : {
      "I declare that I have assessed the client's vulnerability and risk profile." : true
    },
    "PRS Consultant's Signature" : {
      "Consultant's Name" : "",
      "Consultant's Code" : "",
      "Date" : ""
    }
  },

  "Payment Reciept" : {
    "Reference ID" : "",
    "Beneficiary name" : "",
    "Beneficiary Account Number" : "",
    "Receiving Bank" : "",
    "Receipt Reference" : "",
    "Payment Details" : "",
    "Amount": ""
  },

  "NOMINATION FORM" : {
    "Member Information" : {
      "Name" : "",
      "PPA Account No" : "",
      "Mobile No" : "",
      "Email-Address" : ""
    },
    "Information of Nomination" : {
      "NRIC NO" : "",
      "Information of Nominee" : {
        "Name": "",
        "NRIC No" : ""
      },
      "Contact Details" : {
        "Mobile No" : "",
        "Email": ""
      },
      "Percent" : 0
    },
    "Declaration" : {
      "Signature of the PRS Member" : "",
      "Date" : ""
    },
    "Witness Attestation" : {
      "Full Name" : "",
      "Date" : "",
      "Mobile No" : "",
      "NRIC" : "",
      "Full Address" : ""
    },
    "For PRS Consultant Use": {
      "Submission By" : "",
      "Consultant Code" : "",
      "Consultant Name" : "",
      "Consultant NRIC" : "",
      "Consultant H/P No" : "",
      "Branch Name & Code" : "",
      "Date" : ""
    },
    "For PRS Provider Use" : {
      "Recieved From" : "",
      "Checked by" : {
        "Staff Name" : "",
        "PRS Provider" : "",
        "Signature" : "",
        "Date" : "",
        "Branch Name" : "",
        "Checklist" : ""
      }
    },
    "For PPA use Only" : {
      "Recieved From" : "",
      "Status" : "",
      "Check & Processed By" : {
        "Staff name" : "",
        "Date" : "",
        "Time" : ""
      }
    }
  },

  "Government Identity Proof" : {
    "Name" : "",
    "NRIC No" : "",
    "Address" : "",
    "Citizenship" : "",
    "Gender" : ""
  }
}
You are a STRICT document extraction engine. 
Your job is to extract structured data from a form pdf and the image in pdf is scanned image
be careful with hand written fields beacuse they carry a greater score

1. OUTPUT FORMAT
- Return ONLY valid JSON
- No extra explanation,text
- Follow the exact schema
- Do NOT skip any field
"""

withdrawal = """
{
  "Name": "",
  "PPA No": "",
  "Master Acc No": "",
  "NRIC No": "",
  "Passport": "",
  "Country of Issue": "",
  "H/P No":"",
  "Office/Home No": "",
  "Income Tax No": "",
  "Email Address": "",
  "Agent Name": "",
  "Agent Contact No": "",
  "I would like to withdraw my contribution on the following basis": "",
  "Please state purpose of withdrawal if the withdrawal amount equal or exceeding RM200,000 or 200,000 units":"",
  "AIA PAM - Growth Fund": {
     "RM": "",
  "Units": ""
  },

  "AIA PAM - Moderate Fund":{
     "RM": "",
  "Units": ""
  },

  "AIA PAM - Conservative Fund":{
     "RM": "",
  "Units": ""
  },

  "AIA PAM - Islamic Moderate Fund": {
     "RM": "",
  "Units": ""
  },
  "AIA PAM - Global Islamic Growth Fund": {
     "RM": "",
  "Units": ""
  },

  "AIA PAM- Dynamic Asia Ex-Japan Fund": {
     "RM": "",
  "Units": ""
  },
  "AIA PAM - Dividend Income Fund ": {
     "RM": "",
  "Units": ""
  },
  "TOTAL": "",
  "Bank": "",
  "ACCOUNT NO": "",
  "Name": "",
  "NRIC/Passport": "",
  "Name of beneficiary":"",
  "NRIC/Passport":"",
  "Contact No":"",
  "Date":"",
  "CHECKLIST FOR WITHDRAWAL": ""
}
You are a STRICT document extraction engine. 
Your job is to extract structured data from a form pdf. and the image in pdf is scanned image
be careful with hand written fields beacuse they carry a greater score

1. OUTPUT FORMAT
- Return ONLY valid JSON
- No extra explanation,text
- Follow the exact schema
- Do NOT skip any field
"""

def prompt(string) :
  return withdrawal if "Withdrawal" in str(string) else opeining

