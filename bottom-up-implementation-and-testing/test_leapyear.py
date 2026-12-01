from leapyear import is_leap_year

def test_is_leap_year_returns_true_for_years_divisible_by_400() -> None:
    # Automated tests, esp. unit tests, are usually organized according
    # to the AAA pattern (arrange, act, assert).
    # 1. Arrange the inputs and expectations.
    # 2. Act; call / use the system under test (SUT; i.e., the code being
    #        tested), and collect its actual outputs
    # 3. Assert / verify that the produced outputs match the expectations

    # 1. Arrange
    year = 1600
    expected_output = True

    # 2. Act
    actual_output = is_leap_year(year)

    # 3. Assert
    assert actual_output == expected_output,\
            (f'Expected is_leap_year({year}) to return'
             f' {expected_output}, but got {actual_output}')

def test_is_leap_year_returns_true_for_years_divisible_by_4_but_not_100() -> None:
    # Automated tests, esp. unit tests, are usually organized according
    # to the AAA pattern (arrange, act, assert).
    # 1. Arrange the inputs and expectations.
    # 2. Act; call / use the system under test (SUT; i.e., the code being
    #        tested), and collect its actual outputs
    # 3. Assert / verify that the produced outputs match the expectations

    # 1. Arrange
    year = 1504
    expected_output = True

    # 2. Act
    actual_output = is_leap_year(year)

    # 3. Assert
    assert actual_output == expected_output,\
            (f'Expected is_leap_year({year}) to return'
             f' {expected_output}, but got {actual_output}')


def test_is_leap_year_returns_false_for_years_divisible_by_100_but_not_400() -> None:
    # Automated tests, esp. unit tests, are usually organized according
    # to the AAA pattern (arrange, act, assert).
    # 1. Arrange the inputs and expectations.
    # 2. Act; call / use the system under test (SUT; i.e., the code being
    #        tested), and collect its actual outputs
    # 3. Assert / verify that the produced outputs match the expectations

    # 1. Arrange
    year = 1500
    expected_output = False

    # 2. Act
    actual_output = is_leap_year(year)

    # 3. Assert
    assert actual_output == expected_output,\
            (f'Expected is_leap_year({year}) to return'
             f' {expected_output}, but got {actual_output}')

def test_is_leap_year_returns_false_for_years_not_divisible_by_4() -> None:
    # Automated tests, esp. unit tests, are usually organized according
    # to the AAA pattern (arrange, act, assert).
    # 1. Arrange the inputs and expectations.
    # 2. Act; call / use the system under test (SUT; i.e., the code being
    #        tested), and collect its actual outputs
    # 3. Assert / verify that the produced outputs match the expectations

    # 1. Arrange
    year = 1500
    expected_output = False

    # 2. Act
    actual_output = is_leap_year(year)

    # 3. Assert
    assert actual_output == expected_output,\
            (f'Expected is_leap_year({year}) to return'
             f' {expected_output}, but got {actual_output}')
