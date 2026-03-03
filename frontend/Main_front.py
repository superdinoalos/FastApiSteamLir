import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
from streamcolab.frontend.house_front import check_house
from streamcolab.frontend.student_front import check_student
from streamcolab.frontend.titanic_front import check_titanic
from streamcolab.frontend.bank_front import check_bank
from streamcolab.frontend.mashrooms_front import check_mashrooms
from streamcolab.frontend.diabet_front import check_diabet
from streamcolab.frontend.avocado_front import check_avocado
from streamcolab.frontend.telecom_front import check_telecom

with st.sidebar:
    name = st.radio('ML models:', ['Info', 'House', 'Student', 'Titanic', 'Bank',
                                   'Mashrooms', 'Diabet', 'Avocado', 'Telecom'])

if name =='Info':
    st.title('Welcome')
    st.text('Student — успеваемость школьнков')
    st.text('Titanic — выжившие на борту титаника')
    st.text('House — стоимость квартир')
    st.text('Bank — банковская аналитика')
    st.text('Diabet — диагностика диабета')
    st.text('Avocado — авокадо')
    st.text('Mushroom — грибы')
    st.text('Telecom — телеком')


elif name == 'House':
    check_house()

elif name == 'Student':
    check_student()

elif name == 'Titanic':
    check_titanic()

elif name == 'Bank':
    check_bank()

elif name == 'Mashrooms':
    check_mashrooms()

elif name == 'Diabet':
    check_diabet()

elif name == 'Avocado':
    check_avocado()

elif name == 'Telecom':
    check_telecom()