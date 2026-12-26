# Limit of a Learning Rate Schedule

A learning rate sets the scale of a training update. A schedule can make each update tiny while still allowing a large total change over many steps. Three different quantities describe that behavior.

## A step and a sum tell different stories

At step $t$, the rate $\alpha(t)$ scales the gradient. For a constant gradient of magnitude one in a fixed direction, the distance traveled is the sum of the rates. If that sum has a finite limit, the optimizer has a finite travel budget in this example.

Consider the rates $1, 1/2, 1/3, 1/4, \ldots$. Each term gets smaller. Yet the two terms from $1/3$ through $1/4$ add up to at least $1/2$, and the next four terms each contribute at least $1/8$. Every time we double the block size we collect at least another half. This is why the **harmonic series** grows without bound.

## Why the squares matter

Suppose each gradient contains independent noise with mean zero and variance one. Scaling the noise by a learning rate scales its variance by the **square** of that rate. The cumulative variance of these noise contributions is therefore the sum of the squared rates.

In the harmonic example the first three squared terms total $1+1/4+1/9$. The next blocks contribute less and less. In general, the series with terms $1/t^p$ starting at $t=1$ converges exactly when $p>1$.

## Which part of the schedule dominates?

For positive decay $k$, the denominator $1+kt$ eventually behaves like $kt$. Compare the resulting rate with a constant multiple of $1/t$ and consider what happens to the power of $t$ after squaring. A finite number of early steps cannot change convergence.

That comparison assumes a positive initial rate $\alpha_0$ and a growing denominator. A rate that stays constant contributes the same amount on every step, so the value of that constant matters. These checks describe the schedule alone. Convergence of training also depends on the loss and the gradients.