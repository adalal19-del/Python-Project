import streamlit as st
from datetime import date
st.title('🎉 Employee DOB and Work Anniversay Update')
st.write('Birthday and Work Anniversary Dashboard')
def d():
    name=['Dilip', 'Atul','Sudhir','Pawan','Yukti','Aman','Preeti','Ratna','K Pushpa','Ajay Bunga','Ratan','Shanti','Saurabh','Manisha','Poonam','Seema','Urvashi','Samrat','Shubham']
    dob=['13/12/1947','12/10/1990','04/04/1981','22/08/1981','16/12/1994','01/02/1997','04/03/1995','05/04/2000','11/04/1998','14/05/2000','15/05/2000','16/06/2000','17/08/2000','19/09/2000','20/09/2000','14/10/2002','15/10/2003','17/11/2000','18/12/2000']
    WA=['13/12','15/12','01/01','10/07','17/12','18/12','19/12','01/01','01/02','15/03','17/03','31/03','16/07','20/07','28/12','10/10','15/11','19/12','20/12']
    joining_year=[2020,2021,2019,2022,2020,2020,2021,2023,2023,2023,2024,2025,2026,2025,2022,2021,2023,2024,2025]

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
def options():
    ch = st.radio(
        'Do you want to continue?',
        ['Yes', 'No']
    )

    if st.button('Submit'):
        if ch == 'Yes':
            st.write('Let's check who is having birthday or work anniversary')
            d()
        else:
            st.success('Thank you for using this service!')
options()
