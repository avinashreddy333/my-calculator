import streamlit as st

def main():
    st.title("Simple Calculator")
    
    # Input fields for numbers
    col1, col2 = st.columns(2)
    with col1:
        num1 = st.number_input("Enter the first number", value=0.0)
    with col2:
        num2 = st.number_input("Enter the second number", value=0.0)

    # Operation selection
    operation = st.selectbox("Select an operation", ("Addition", "Subtraction", "Multiplication", "Division"))
    
    result = None
    
    # Perform calculation based on selected operation
    if st.button("Calculate"):
        if operation == "Addition":
            result = num1 + num2
        elif operation == "Subtraction":
            result = num1 - num2
        elif operation == "Multiplication":
            result = num1 * num2
        elif operation == "Division":
            if num2 != 0:
                result = num1 / num2
            else:
                st.error("Error: Cannot divide by zero.")
                result = "Undefined"
        
    # Display the result
    if result is not None:
        st.subheader("Result")
        if isinstance(result, (float, int)):
            st.success(f"The result is: **{result}**")
        else:
            st.warning(f"The result is: **{result}**")

if __name__ == "__main__":
    main()