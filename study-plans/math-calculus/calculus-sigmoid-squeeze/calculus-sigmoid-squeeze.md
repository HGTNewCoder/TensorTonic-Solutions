# Sigmoid Boundedness via Squeeze Theorem

The sigmoid turns a real score into a probability. For extreme scores, large changes in the input barely move the output. Bounds help quantify this **saturation** even when the exact probability is hard to read from a plot.

## Trapping a probability between two curves

The squeeze theorem says that if two bounds approach the same limit, every value trapped between them approaches that limit too. The useful bound for sigmoid depends on which end of the real line we are studying.

Write $\sigma(x)$ for the sigmoid at score $x$. Multiplying its numerator and denominator by $e^x$ gives

$$
\sigma(x)=\frac{e^x}{1+e^x}.
$$

The denominator exceeds one, so the probability is smaller than $e^x$. As $x$ moves far to the left, this upper bound approaches zero. The probability is always positive, which supplies the other side of the squeeze.

## The other tail follows by reflection

Sigmoid has the symmetry $1-\sigma(x)=\sigma(-x)$. The distance from the top of the probability range at $x$ is the distance from the bottom at $-x$. Applying the first bound to the reflected score gives

$$
0<1-\sigma(x)<e^{-x}.
$$

For large positive scores, the gap to one must therefore shrink to zero. Near the middle, an exponential bound can extend outside the probability range. The endpoints zero and one then give tighter bounds.

## A bound and an actual distance

At $x=\log 9$, where the logarithm is natural, $e^{-x}=1/9$. The lower bound is $8/9$, the upper bound is one and the probability is $9/10$. Its actual distance from one is $1/10$, slightly smaller than the bound $1/9$.

That distinction matters near a cutoff. A loose bound may leave the classification undecided even when the actual probability settles it. In a network, saturation also means that the local slope $\sigma(x)(1-\sigma(x))$ is small, so little gradient passes through that activation.