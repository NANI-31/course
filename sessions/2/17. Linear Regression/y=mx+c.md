Let's understand $y = mx + c$ deeply using your Machine Learning house price prediction project.

Imagine you have a dataset containing information about houses:

| Area (sq. ft.) | Bedrooms | Age (years) | Price (₹) |
| --- | --- | --- | --- |
| 1000 | 2 | 10 | 40 lakh |
| 1500 | 3 | 5 | 60 lakh |
| 2000 | 3 | 8 | 75 lakh |
| 2500 | 4 | 2 | 100 lakh |
| 3000 | 4 | 1 | 120 lakh |

Your goal:

Give the machine learning model the area, bedrooms and age, and make it predict the house price.

To understand how the model learns, we first need to understand one very important equation:

# 1. Understanding $y = mx + c$

This is the equation of a straight line.

# $y = mx + c$

Blue: prediction line

Green: intercept

There are four important things here:

- $y$: Output
- $x$: Input
- $m$: Slope
- $c$: Intercept

Let's understand each one.

# 2. What is X?

In machine learning, X represents the input or feature.

For example:

You want to predict a house price.

You provide:

- Area = 1500 sq. ft.

The input is:

$$
x = 1500
$$

The model receives 1500 and tries to calculate the price.

Think of X as the information you give to the machine learning model.

# 3. What is Y?

Y represents the output.

In your house price project:

$$
y = \text{House Price}
$$

Suppose:

- Input area = 1500 sq. ft.
- Actual house price = ₹60 lakh.

Then:

$$
x = 1500
$$

$$
y = 60
$$

Here, we are measuring price in lakhs.

Important distinction:

- Actual Y: The real price from your dataset.
- Predicted Y: The price calculated by your model.

We usually write predicted Y as:

$$
\hat y
$$

The hat symbol means prediction.

# 4. What exactly is M? (Most important)

M represents the slope of the line.

But what does slope mean?

Imagine two houses:

| Area | Price |
| --- | --- |
| 1000 sq. ft. | ₹40 lakh |
| 2000 sq. ft. | ₹80 lakh |

Area increased by 1000 sq. ft.

Price increased by ₹40 lakh.

So:

$$
m = \frac{\text{Change in Price}}{\text{Change in Area}}
$$

$$
m = \frac{80-40}{2000-1000}
$$

$$
m = \frac{40}{1000}
$$

$$
\boxed{m=0.04}
$$

What does 0.04 mean?

It means:

For every additional 1 sq. ft., the predicted price increases by 0.04 lakh.

Since 0.04 lakh = ₹4,000:

Every additional square foot increases the predicted price by ₹4,000 in this simplified example.

This is the meaning of slope.

## Understand M visually

## Experiment with the slope

Change M and observe how the prediction line changes.

Slope (m)

### 0.6

- Smaller slope → flatter line.
- Larger slope → steeper line.
- Zero slope → horizontal line.

Think about it:

If M is high, increasing the area causes a bigger increase in predicted price.

If M is low, increasing the area causes a smaller increase in predicted price.

In machine learning, the model learns the value of M from training data.

# 5. What is C?

C represents the intercept.

It is the value of Y when X is zero.

Let's take:

$$
y = 0.04x + 10
$$

Here:

- $m = 0.04$
- $c = 10$

If the area is zero:

$$
y = 0.04(0)+10
$$

$$
y=10
$$

So the line crosses the Y-axis at 10.

In our simplified house pricing example, this means the model starts with a base predicted price of ₹10 lakh.

C shifts the entire line up or down.

- Increase C → line moves upward.
- Decrease C → line moves downward.

Note: This is a mathematical starting point, not necessarily the real price of a zero-area house.

# 6. Now combine everything

Suppose our model has learned:

$$
\boxed{y=0.04x+10}
$$

We want to predict the price of a house with an area of 2000 sq. ft.

Step 1:

$$
x=2000
$$

Step 2: Substitute X.

$$
y=0.04(2000)+10
$$

Step 3: Multiply.

$$
y=80+10
$$

Step 4:

$$
\boxed{y=90\text{ lakh}}
$$

Predicted price: ₹90 lakhThis is how a simple linear regression model makes a prediction.

# 7. But your project has THREE inputs\!

This is where things become interesting.

Your dataset has:

1. Area
2. Bedrooms
3. Age

So, can we still use $y=mx+c$?

Yes, but we extend the equation.

Instead of one X, we use three X variables.

$$
\boxed{y=m_1x_1+m_2x_2+m_3x_3+c}
$$

This is called Multiple Linear Regression.

Let's understand each variable:

| Symbol | Meaning |
| --- | --- |
| $x_1$ | Area |
| $x_2$ | Number of bedrooms |
| $x_3$ | Age |
| $m_1$ | Area coefficient |
| $m_2$ | Bedroom coefficient |
| $m_3$ | Age coefficient |
| $c$ | Intercept |
| $y$ | Predicted price |

Notice something important:

We now have three M values.

Why?

Because each feature can affect the house price differently.

- Area might increase the price.
- More bedrooms might increase the price.
- Greater age might decrease the price.

The model learns how much each feature contributes.

## 8. A complete numerical example

Imagine the model has learned these coefficients:

$$
y=0.03x_1+5x_2-0.5x_3+10
$$

These values are illustrative.

Now a customer provides:

- Area = 2000 sq. ft.
- Bedrooms = 3
- Age = 10 years

Let's substitute:

$$
y=0.03(2000)+5(3)-0.5(10)+10
$$

Calculate each part:

$$
=60+15-5+10
$$

$$
\boxed{y=80\text{ lakh}}
$$

## How the model calculates the price

Area contribution

+ ₹60 lakh

Bedroom contribution

+ ₹15 lakh

Age contribution

− ₹5 lakh

Intercept

+ ₹10 lakh

Predicted house price

# ₹80 lakh

This is the fundamental mathematical idea behind your house price prediction project.

# 9. But who decides M and C?

This is the most important machine learning question.

You might wonder:

"Who gives the model these values?"

The answer:

The model learns them during training.

Suppose we have 1,000 houses in our dataset.

Each house has:

- Area
- Bedrooms
- Age
- Actual price

Initially, the model doesn't know the correct coefficients.

It might start with:

$$
m_1=0,\quad m_2=0,\quad m_3=0,\quad c=0
$$

It predicts ₹0 for every house.

Obviously, that's wrong\!

So the model compares its predictions with actual prices.

This difference is called the error or residual.

For example:

| Actual price | Predicted price | Error (actual − predicted) |
| --- | --- | --- |
| 40 lakh | 35 lakh | 5 lakh |
| 60 lakh | 55 lakh | 5 lakh |
| 75 lakh | 80 lakh | -5 lakh |
| 100 lakh | 90 lakh | 10 lakh |

The model tries to reduce these errors.

For ordinary least squares linear regression, it finds coefficients that minimize the sum of squared errors:

$$
\boxed{MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2}
$$

Here:

- $n$ = Number of houses.
- $y_i$ = Actual price.
- $\hat y_i$ = Predicted price.

The model adjusts the coefficients to minimize this error.

This process is called training.

# 10. How the complete machine learning process works

Training dataset

Area, Bedrooms, Age, Actual Price

Machine Learning Model

Linear Regression

Learn coefficients

$m_1,m_2,m_3,c$

Trained model

$\hat y=m_1x_1+m_2x_2+m_3x_3+c$

New house information

2000 sq. ft., 3 bedrooms, 10 years

Predicted price

# ₹80 lakh

# 11. Test your understanding

Let's see whether you've understood the equation.

Knowledge check

0/4 answered

1. In y = mx + c, what does M represent?

Input value

Slope / coefficient

Predicted price

Number of houses

2. If c = 10, what is Y when X = 0?

0

10

1

Cannot calculate

3. In house price prediction, what does Y represent?

Area

Bedrooms

House price

House age

4. If your model uses area, bedrooms and age, how many coefficients do you need?

1

2

3

4

 Check my answers

## 12. The five things you should remember

1. X = Input (area, bedrooms, age).
2. Y = Output (house price).
3. M = How much each input influences the prediction.
4. C = Starting value (intercept).
5. Training = The process of learning the best M values and C from data.

One final important distinction: $y=mx+c$ describes a straight line for one input. When you have multiple inputs, the equation becomes a plane or, in higher dimensions, a hyperplane.

My recommendation for your next learning step: Understand how Linear Regression actually finds the best values of M and C from a dataset, including how the error changes when the model makes a wrong prediction. That's where machine learning truly begins.