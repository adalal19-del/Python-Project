import streamlit as st
from datetime import date
st.title('🎉 Employee DOB and WA Automation')
st.write('Birthday and Work Anniversary Dashboard')
def d():
    name=['Ajay Bunga','Aman','Dilip','Atul']
    dob=['13/12/1947','12/10/1990','04/04/1981','22/08/1981']
    WA=['13/12','15/12','01/01','10/07']
    joining_year=[2020,2021,2019,2022]

    today= date.today()
    today_dob=today.strftime('%d/%m')
    today_WA=today.strftime('%d/%m')

    st.write('Today:', today)
    st.write('Today DOB Format:', today_dob)
    st.write('Today WA Forma:',today_WA)
    for i in range(len(name)):
        employee_dob = dob[i][:5].replace('/','')
        if employee_dob == today_dob.replace('/', ''):
            st.success('🎂Happy birthday' +name[i])
            st.balloons()
        employee_WA=WA[i]
        if employee_WA==today_WA:
            service_years=today.year-joining_year[i]
            st.success('🎉Happy Work Anniversay' +name[i])
            st.balloons()
            st.write(name[i],'completed',service_years,'year with the R1RCM')
d()
def options():
    ch=input('you want continue y/n...').lower()
    if ch=='y':
        d()
        st.write('You choose the y option')
    else:
        st.write('Thank you for use of this service')
d()
options()
