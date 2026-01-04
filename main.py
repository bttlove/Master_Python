import streamlit as st
from factorial import factorial
def main():
    st.title("Factorial Calculator")
    number = st.number_input("Enter a number to calculate its factorial:", min_value=0, max_value=100)
    if st.button("Calculate"):
        result = factorial(number)
        st.write(f"The factorial of {number} is {result}")
if __name__ == "__main__":
    main()