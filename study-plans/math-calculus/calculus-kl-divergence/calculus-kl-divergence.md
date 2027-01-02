# Relative entropy and Gaussian tails

Suppose a source draws symbols according to $P$, but a model predicts them using $Q$. A symbol the model considers rare carries a high surprise, measured by $-\log Q_i$. **KL divergence** measures the average extra surprise from using the model instead of the source's own probabilities. Natural logarithms measure this gap in nats.

## Why the order matters

For a symbol $i$, the extra surprise is $\log(P_i/Q_i)$. It can be negative when the model overestimates the symbol's probability. The average weights each difference by how frequently the source produces that symbol.

Consider a source with probabilities $(0.75,0.25)$ and a model with probabilities $(0.5,0.5)$. Their two contributions are

$$
0.75\log(1.5)\approx 0.3041
$$

$$
0.25\log(0.5)\approx -0.1733
$$

Together they give about $0.131$ nats. Reversing the distributions changes the weights as well as the signs, giving about $0.144$ nats. The exact average is nonnegative. One way to see why is to apply $-\log u\geq 1-u$ to the ratio $Q_i/P_i$ wherever $P_i$ is positive and sum the weighted inequalities.

A symbol with zero source probability contributes nothing. Evaluating a logarithm of zero first can still produce an undefined numerical result. In the opposite case, a model assigning zero probability to a possible event incurs infinite surprise.

## What changes for a density

For continuous observations the weight of a short interval near $x$ is approximately $p(x)\,dx$. The same average becomes

$$
D=\int p(x)\log\frac{p(x)}{q(x)}\,dx.
$$

A Gaussian log density is a constant minus half the squared distance from its mean in standard deviations. Even when a density is too small to represent, that squared distance may be perfectly ordinary. Subtracting log densities keeps this information.

## A check using equal spreads

If both Gaussians have standard deviation $s$, their normalization terms cancel. Under the first distribution the average squared distance to its own mean is $s^2$. Moving the reference point by $a$ increases that average to $s^2+a^2$ because the centered deviation has mean zero. The extra surprise is therefore $a^2/(2s^2)$. A shift of one standard deviation costs half a nat.

The analytic average includes the entire real line. Numerical integration covers a finite interval, where Simpson's rule approximates each pair of subintervals by a parabola. Narrowing the spacing can resolve a sharp peak, but it cannot recover contributions outside the chosen interval. Even a finely sampled result can differ slightly from the analytic value.