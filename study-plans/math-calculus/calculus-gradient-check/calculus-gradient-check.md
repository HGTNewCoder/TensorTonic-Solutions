# Finite Difference Gradient Checking

A gradient check compares an analytical derivative with the slope measured by moving the input a small distance. It can reveal a missing factor or an incorrect sign. How much confidence to place in the comparison depends on the size of the move.

## Why symmetry helps

Let $f$ be a smooth function, $x$ the input and $h$ a positive step. The forward difference measures slope on the interval to the right of $x$. The backward difference looks to the left. On a curved graph these slopes usually disagree.

For the example $f(x)=x^2$ at $x=2$, the exact slope is $4$. With $h=0.1$, the nearby values are $3.61$, $4$ and $4.41$. The two one-sided slopes are

$$
\frac{4.41-4}{0.1}=4.1
$$

and

$$
\frac{4-3.61}{0.1}=3.9.
$$

Their average is the central difference. The two errors cancel exactly for this quadratic. For a more general smooth function, higher-order terms may remain.

## What changes as the step shrinks

A Taylor expansion around $x$ gives opposite leading errors for the two one-sided slopes. They are approximately $h f''(x)/2$ and its negative, where $f''$ measures curvature. Averaging cancels that term. With a bounded third derivative nearby, the remaining central error is of order $h^2$.

When these leading terms dominate, dividing the step by ten reduces a one-sided error roughly tenfold and a central error roughly a hundredfold. At points where a leading term vanishes, the pattern can differ.

## Why smaller steps can give worse estimates

A computer stores rounded function values. As $h$ shrinks, the two values being subtracted become nearly equal. The rounding error in their difference is then divided by a tiny interval. Eventually even the perturbed input can round back to $x$.

The absolute error measures distance from the supplied reference regardless of which side the estimate falls on. Comparing errors across a range of steps shows where rounding starts to outweigh the benefit of a narrower interval. Different methods can reach their smallest error at different steps, and an exact match at one step need not hold at its neighbors.