# Execution Guide for Test Framework (Final)

## 1. Install Dependencies

``` bash
pip install behave python-dotenv
```

------------------------------------------------------------------------

## 2. Configure Environment

Create a `.env` file in the project root:

``` bash
TEST_SUITE=@test
```

------------------------------------------------------------------------

## 3. Project Structure (Important)

    project/
    ├── run_behave.py
    ├── .env
    └── tests/
        ├── environment.py
        ├── steps/
        │   ├── login_steps.py
        │   └── common_steps.py
        │
        ├── login/
        │   └── login.feature
        │
        ├── signup/
        │   └── signup.feature

Key Rules: - `steps/` must be directly under `tests/` - Do NOT keep
`steps/` inside nested folders like `feature/` - Keep `.feature` files
inside module folders (login, signup, etc.)

------------------------------------------------------------------------

## 4. Run Using Script

``` bash
python run_behave.py
```

------------------------------------------------------------------------

## 5. Run All Tests

``` bash
behave tests
```

------------------------------------------------------------------------

## 6. Run Tests with Tag

``` bash
behave tests --tags=@test
```

------------------------------------------------------------------------

## 7. Run Specific Feature

``` bash
behave tests/login/login.feature
```

------------------------------------------------------------------------

## 8. Run Specific Scenario

``` bash
behave tests/login/login.feature -n "Scenario Name"
```

------------------------------------------------------------------------

## 9. Run Multiple Tags

``` bash
behave tests --tags="@smoke or @regression"
```

------------------------------------------------------------------------

## 10. Troubleshooting

-   If `behave` is not recognized:

``` bash
pip install behave
```

-   If steps are not detected:
    -   Ensure `steps/` folder is directly under `tests/`
-   If no tests are executed:
    -   Verify that tags in `.feature` files match the `.env` file

------------------------------------------------------------------------

## Summary

-   Run all tests from `tests/`
-   Use tags to filter execution
-   Keep a flat `steps/` directory under `tests/`
-   Avoid deep nesting for step definitions

## pip install opencv-python
## pip install numpy pyautogui
## install pip in venv 
## pip install behave
## pip install behave-html-formatter - not using 