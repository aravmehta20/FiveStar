import os
import sys
from utilities.emailprotocol import sendEmail
from utilities.gsheetutils import get_all_rows, update_cell_by_column
from utilities.dateutils import add_days, is_today
from utilities.templateHandler import render_sms_template, render_email_body_template, render_email_subject_template

CLIENT_GSHEET_URL = "https://docs.google.com/spreadsheets/d/1gvh69XaYtrL96PecqdbD-GM3nATegdCuP9hITDSmNVE/"
to_be_contacted = []
def getRowsSafely(url,worksheet):
    rows = {}
    try:
        rows = get_all_rows(
            url,
            worksheet
        )
        print("\n=== SUCCESS ===")
        print(f"Found {len(rows)} results(s)\n")
        print(rows)
        return rows

    except Exception as e:
        print("\n=== ERROR ===")
        print(type(e).__name__)
        print(e)

#scrape all rows of the client list
client_data = getRowsSafely(CLIENT_GSHEET_URL, "Clients")
#iterate through client data
for client in client_data:
    #skip empty rows
    if(client["client_name"]==""):
        continue
    #retrieve each client's g sheet data
    client_editor_link = client["client_editor_link"]
    client_config_link = client["client_config_link"]
    client_editor_data = getRowsSafely(client_editor_link, "General")
    #update date_added column in config sheet based on client editor data
    iteration = 1
    for customer in client_editor_data:
        #skip customers that have no first/last name
        if(customer["first_name"]=="" and customer["last_name"]==""):
            ######clear row in config file
            iteration +=1
            continue
        current_date_added = customer["date_added"]
        update_cell_by_column(client_config_link, "Contact", iteration+1, "date_added", current_date_added)
        iteration +=1
    #retrieve client_config_data
    client_config_data = getRowsSafely(client_config_link, "Contact")
    delay_config = getRowsSafely(client_config_link, "Delay")
    
    #create delay map
    delay_map = {} 
    for interaction in delay_config:
        current_contact_count = interaction["contact_count"]
        current_delay = interaction["delay_days"]
        delay_map[current_contact_count] = current_delay

    #create message_template map
    message_template_map = {} 
    for interaction in delay_config:
        current_contact_count = interaction["contact_count"]
        current_message_template = interaction["message_template"]
        message_template_map[current_contact_count] = current_message_template
    
    #iterate through config sheet
    iteration = 1
    for customer in client_config_data:
        #skip customers that have no date_added value
        if(customer["date_added"]==""):
            iteration +=1
            continue
        #rows with a value in the date_added column and no value in the next_contact_at column gain a value in the next_contact_at column
        if(customer["date_added"]!="" and customer["next_contact_at"]==""):
            #calculate next_contact_at
            current_date_added = customer["date_added"]
            days_to_add = int(delay_map[customer["contact_count"]])
            current_next_contact_date = add_days(current_date_added,days_to_add)
            #update next_contact_at
            update_cell_by_column(client_config_link, "Contact", iteration+1, "next_contact_at", current_next_contact_date)
            customer["next_contact_at"] = current_next_contact_date
        iteration+=1

    #iterate through config sheet
    iteration = 1
    for customer in client_config_data:
        #skip customers that have no next_contact_at value
        if(customer["next_contact_at"]=="" or customer["next_contact_at"]=="done"):
            iteration +=1
            continue
        #retrieve current_contact_count
        current_contact_count = customer["contact_count"]

        #rows with a value in the next_contact_at column that equals today's date will increase contact_count by one
        if(is_today(customer["next_contact_at"])):
            current_contact_count +=1
            customer["contact_count"] = current_contact_count
            update_cell_by_column(client_config_link, "Contact", iteration+1, "contact_count", current_contact_count)
            #THEN update the next_contact_at column 

            #if max # of contacts occurred, end campaign
            if(current_contact_count>(len(delay_config)-1)):
                to_be_contacted.append(customer["customer_id"])
                update_cell_by_column(client_config_link, "Contact", iteration+1, "next_contact_at", "done")
                iteration +=1
                continue
            current_date_added = customer["date_added"]
            days_to_add = int(delay_map[current_contact_count])
            current_next_contact_date = add_days(current_date_added,days_to_add)
            update_cell_by_column(client_config_link, "Contact", iteration+1, "next_contact_at", current_next_contact_date)
            #THEN store their customer_id value in a to_be_contacted list
            to_be_contacted.append(customer["customer_id"])
        iteration+=1
    print(to_be_contacted)#delete later

    #iterate through to_be_contacted list and send emails + sms
    for customer_id in to_be_contacted:
        customer = client_editor_data[customer_id-1]
        current_contact_count = client_config_data[customer_id-1]["contact_count"]
        message_template_name = message_template_map[current_contact_count-1]
        print(message_template_name)
        phone = customer.get("phone", "none")
        email = customer.get("email", "none")
        customer["business_name"] = client["client_name"]
        customer["review_link"] = client["review_link"]
        if(phone!="none"):
            #send sms
            print("")
        if(email!="none"):
            subject = render_email_subject_template(message_template_name, customer)
            body = render_email_body_template(message_template_name, customer)
            sendEmail(subject, body, email)



