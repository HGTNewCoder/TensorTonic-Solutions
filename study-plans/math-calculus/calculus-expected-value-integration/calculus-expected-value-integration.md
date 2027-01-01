# Expected Value via Numerical Integration

An expectation is an average weighted by probability. For a continuous variable $X$ with density $p$, the probability in a narrow interval near $x$ is approximately its width times $p(x)$. To average squared observations, each interval contributes its probability times the squared value there.

## The second moment includes the mean

Let $\mu$ be the mean of $X$ and $\sigma$ its standard deviation. The **second moment** measures average squared distance from zero. Variance measures average squared distance from the mean.

Expanding the square in the variance and using $\mathbb{E}[X]=\mu$ gives

$$
\sigma^2=\mathbb{E}[X^2]-\mu^2.
$$

Moving a Gaussian away from zero while keeping its spread fixed therefore increases its second moment. This identity gives an independent reference for the area under $x^2p(x)$.

## Lines and parabolas estimate the same area

Divide an interval of length $b-a$ into $n$ equal pieces of width $h=(b-a)/n$. Adjacent pieces share an endpoint. The trapezoidal rule connects neighboring heights with straight lines and multiplies each pair's average height by the width. An interior height contributes to two neighboring trapezoids.

Simpson's rule fits a parabola through three successive points spanning two pieces. Integrating that parabola gives the middle height four times the weight of either end. Neighboring pairs share an end, which accounts for the alternating weights and the need for an even number of pieces.

For a simple example, take the curve $x^2$ on $[0,2]$ with heights $0$, $1$ and $4$. The two trapezoids have areas $0.5$ and $2.5$, for a total of $3$. Simpson's parabola matches this curve exactly and gives

$$
\frac{1}{3}(0+4\cdot1+4)=\frac{8}{3}.
$$

## Why the error can stop improving

For a smooth curve on a fixed interval, trapezoidal error is generally of order $h^2$ and Simpson error of order $h^4$. These estimates describe the area **inside the interval**. A coarse grid can still miss important parts of a peak, and either rule can be closer on a particular grid.

A Gaussian extends beyond five standard deviations in both directions. For a standard normal variable, the two tails beyond $[-5,5]$ contribute about $0.00001544$ to the second moment. Squaring the observation gives these rare values extra weight.

Increasing the number of intervals improves the estimate inside the window while leaving the omitted area unchanged. A coarse estimate can even overshoot by nearly the missing amount. Its apparent agreement with the full moment can disappear when the grid becomes finer.