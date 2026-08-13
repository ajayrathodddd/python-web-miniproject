from django.http import HttpResponse
import pandas as pd
from django.shortcuts import render
from .models import Applicant, Connection, Status
from datetime import datetime

def index(request):
    return render(request, "index.html")

def login(request):
    return render(request, "login.html")

def uploaddata(request):
    try:
        # 1. Corrected file path
        filepath = 'electricity_board_case_study.csv'
        df = pd.read_csv(filepath, encoding='latin-1')

        # Clean column headers (removes whitespace like ' Ownership')
        df.columns = df.columns.str.strip()

        for index, row in df.iterrows():
            # 2. Lowercase variable name (applicant) to avoid overwriting Model class (Applicant)
            applicant, _ = Applicant.objects.get_or_create(
                Applicant_Name=row['Applicant_Name'],
                Gender=row['Gender'],
                Distict=row['District'],  # Matches 'Distict' field in models.py
                State=row['State'],
                Pincode=row['Pincode'],                 
                Ownership=row['Ownership'], 
                GovtID_Type=row['GovtID_Type'],
                ID_Number=row['ID_Number'],
                Category=row['Category']
            )

            # 3. Create or get Status instance
            status_obj, _ = Status.objects.get_or_create(Status_Name=row['Status'])
            
            # 4. Parse Dates safely
            Date_of_Application = datetime.strptime(str(row['Date_of_Application']), "%d-%m-%Y").strftime("%Y-%m-%d")
            
            # Default optional Date_of_Approval to None if missing/NaN
            Date_of_Approval = None
            if pd.notna(row['Date_of_Approval']):
                Date_of_Approval = datetime.strptime(str(row['Date_of_Approval']), "%d-%m-%Y").strftime("%Y-%m-%d")
                
            # Fixed typo (.strtime -> .strftime)
            Modified_Date = datetime.strptime(str(row['Modified_Date']), "%d-%m-%Y").strftime("%Y-%m-%d")

            # 5. Save Connection record using correct instance variables
            Connection.objects.get_or_create(
                Applicant=applicant,
                Load_Applied=row['Load_Applied'],
                Date_of_Application=Date_of_Application,
                Date_of_Approval=Date_of_Approval,
                Modified_Date=Modified_Date,
                Status=status_obj,  # Pass status instance, not model class
                Reviewer_ID=row['Reviewer_ID'], 
                Reviewer_Name=row['Reviewer_Name'],
                Reviewer_Comments=row['Reviewer_Comments'],
            )

        return HttpResponse("File data successfully uploaded and saved into database!")

    except Exception as e:
        # Displays the exact error if something breaks
        return HttpResponse(f"An error occurred while uploading data: {str(e)}", status=500)