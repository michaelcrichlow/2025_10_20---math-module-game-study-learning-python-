import math
import random

MATH_CONSTANTS = {
    # constants
    "e": "(constant) approximately equal to 2.71828 — Euler's number",
    "inf": "(constant) represents positive infinity",
    "nan": "(constant) represents 'Not a Number'",
    "pi": "(constant) approximately equal to 3.14159 — ratio of circle's circumference to its diameter",
    "tau": "(constant) It is approximately equal to 6.28 and exactly equal to 2π",

    # all the A's
    "acos": "(function) Return the arc cosine (measured in radians) of x.",
    "acosh": "(function) Return the inverse hyperbolic cosine of x.",
    "asin": "(function) Return the arc sine (measured in radians) of x.",
    "asinh": "(function) Return the inverse hyperbolic sine of x.",
    "atan": "(function) Return the arc tangent (measured in radians) of x.",
    "atanh": "(function) Return the inverse hyperbolic tangent of x.",
    "atan2": "(function) Return the arc tangent (measured in radians) of y/x.",

    # All the C's
    "cbrt": "(function) Return the cube root of x.",
    "ceil": "(function) Return the ceiling of x as an Integral.",
    "comb": "(function) Number of ways to choose k items from n items without repetition and without order.",
    "copysign": "(function) Given (x, y) returns the maginude of x with the sign of y (as a float).",
    "cos": "(function) Return the cosine of x (measured in radians).",
    "cosh": "(function) Return the hyperbolic cosine of x.", 

    # The D and E's
    "degrees":"(function) Convert angle x from radians to degrees.",
    "dist":"(function) Return the Euclidean distance between two points p and q.",
    "erf":"(function) Error function at x.",
    "erfc":"(function) Complementary error function at x.",
    "exp":"(function) Return e raised to the power of x.",
    "exp2":"(function) Return 2 raised to the power of x.",
    "expm1":"(function) Return exp(x)-1.",

    # All the Fs
    "fabs":"(function) Return the absolute value of the float x.",
    "factorial":"(function) Find n!.",
    "floor":"(function) Return the floor of x as an Integral.",
    "fma":"(function)Fused multiply-add operation. Compute (x * y) + z with a single round.",
    "fmod":"(function) Return fmod(x, y), according to platform C. x % y may differ.",
    "frexp":"(function) Decomposes a floating-point number into its mantissa and exponent, based on the formula: number = mantissa * 2**exponent. Returns it as the tuple (m, e) where m is a float and e is an integer.",
    "fsum":"(function) Return an accurate floating-point sum of values in the iterable seq.",

    # The G, H and Is
    "gamma":"(function) Gamma function at x.",
    "gcd":"(function) Greatest Common Divisor.",
    "hypot":"(function) Returns the Euclidean norm (as a float). The Euclidian norm is the distance from the origin to the coordinates given.",
    "isclose":"(function) Determine whether two floating-point numbers are close in value.",
    "isfinite":"(function) Return True if x is neither an infinity nor a NaN, and False otherwise.",
    "isinf":"(function) Return True if x is a positive or negative infinity, and False otherwise",
    "isnan":"(function) Return True if x is a NaN (not a number), and False otherwise.",
    "isqrt":"(function) Return the integer part of the square root of the input.",

    # All the Ls
    "lcm":"(function) Least Common Multiple.",
    "ldexp":"(function) Return x * (2**i). This is essentially the inverse of frexp().",
    "lgamma":"(function) Natural logarithm of absolute value of Gamma function at x.",
    "log":"(function) Return the logarithm of x (to the given base).",
    "log10":"(function) Return the base 10 logarithm of x.",
    "log1p":"(function) Returns the natural logarithm of 1 + x, where x is the input argument. This function is particularly useful for achieving higher numerical precision when x is very small (close to zero).",
    "log2":"(function) Return the base 2 logarithm of x.",

    # The M, N and Ps
    "modf":"(function) Return the fractional and integer parts of x as a two-item tuple as floats (fractional_part, integer_part).",
    "nextafter":"(function) Return the floating-point value the given number of steps after x towards y.",
    "perm":"(function) Number of ways to choose k items from n items without repetition and with order.",
    "pow":"(function) Return x**y (x to the power of y).",
    "prod":"(function) Calculate the product of all the elements in the input iterable.",

    # R and S
    "radians":"(function) Convert angle x from degrees to radians.",
    "remainder":"(function) Given (x, y) returns the remainder of dividing x by y (as a float).",
    "sin":"(function) Return the sine of x (measured in radians).",
    "sinh":"(function) Return the hyperbolic sine of x.",
    "sqrt":"(function) Return the square root of x.",
    "sumprod":"(function) Return the sum of products of values from two iterables p and q.",

    # T and U
    "tan":"(function) Return the tangent of x (measured in radians).",
    "tanh":"(function) Return the hyperbolic tangent of x.",
    "trunc":"(function) Truncates the Real x to the nearest Integral toward 0. Only works on integers and floats (unilke int() which works on strings and boolean as well).",
    "ulp":"(function) Stands for “Unit in the Last Place”. Returns the value of the least significant bit of the float x.",
}
math.remainder



def main():
    keys = list(MATH_CONSTANTS.keys())
    random.shuffle(keys)
    total = len(keys)
    count = 0

    for test_key in keys:
        user_key = input(f"\nDefine a function that returns the value for:\n→ {MATH_CONSTANTS[test_key]}\n→ ").strip()
        if user_key == test_key or (user_key == "math." + test_key):
            print("✅ Correct!")
            count += 1
        else:
            print(f"❌ Incorrect: Correct answer was '{test_key}'")

    print(f"\nAll done! You got {count} out of {total} correct.")

if __name__ == '__main__':
    main()


