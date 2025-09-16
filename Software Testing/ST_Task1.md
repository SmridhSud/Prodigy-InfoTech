# Test Cases for Simple Calculator Application

## Test Case ID: TC_CALC_ADD_01
**Test Description:** Verify addition of two positive integers  
**Preconditions:** Calculator is open and ready  
**Test Steps:**
1. Enter first number: 5  
2. Enter second number: 10  
3. Select addition operation (+)  
4. Press equals (=)  
**Expected Results:** Result displayed is 15

## Test Case ID: TC_CALC_SUB_01
**Test Description:** Verify subtraction of a smaller number from a larger number  
**Preconditions:** Calculator is open and ready  
**Test Steps:**
1. Enter first number: 20  
2. Enter second number: 5  
3. Select subtraction operation (-)  
4. Press equals (=)  
**Expected Results:** Result displayed is 15

## Test Case ID: TC_CALC_MUL_01
**Test Description:** Verify multiplication of two decimal numbers  
**Preconditions:** Calculator is open and ready  
**Test Steps:**
1. Enter first number: 2.5  
2. Enter second number: 4.0  
3. Select multiplication operation (*)  
4. Press equals (=)  
**Expected Results:** Result displayed is 10.0

## Test Case ID: TC_CALC_DIV_01
**Test Description:** Verify division of a positive number by a negative number  
**Preconditions:** Calculator is open and ready  
**Test Steps:**
1. Enter first number: 20  
2. Enter second number: -4  
3. Select division operation (/)  
4. Press equals (=)  
**Expected Results:** Result displayed is -5

## Test Case ID: TC_CALC_DIV_02
**Test Description:** Verify division by zero error handling  
**Preconditions:** Calculator is open and ready  
**Test Steps:**
1. Enter first number: 10  
2. Enter second number: 0  
3. Select division operation (/)  
4. Press equals (=)  
**Expected Results:** Display shows error message "Cannot divide by zero"

## Test Case ID: TC_CALC_INVALID_INPUT_01
**Test Description:** Verify handling of non-numeric input  
**Preconditions:** Calculator is open and ready  
**Test Steps:**
1. Enter first number: "abc"  
2. Enter second number: 5  
3. Select addition operation (+)  
4. Press equals (=)  
**Expected Results:** Display shows error message "Invalid input"

## Test Case ID: TC_CALC_BODMAS_01
**Test Description:** Verify expression with BODMAS order (e.g., 2 + 3 * 4)  
**Preconditions:** Calculator supports BODMAS rules  
**Test Steps:**
1. Enter expression: 2 + 3 * 4  
2. Press equals (=)  
**Expected Results:** Result displayed is 14 (multiplication first)
