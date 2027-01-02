# Second-Order Partial Derivatives

A surface can bend sharply in one direction and stay flat in another. A **pure second partial derivative** measures how the slope changes as you move along one coordinate and keep the others fixed. On a loss surface, it tells you how quickly the gradient along that coordinate changes as you adjust a single parameter.

## Holding one coordinate fixed

For a function $f(x,y)$, fixing $y$ gives a curve in $x$. Its slope is the first partial derivative $f_x$. The rate of change of that slope along the same curve is $f_{xx}$. A positive value means the slope is increasing, even if the curve is still going downhill.

For $f(x,y)=\sin(xy)$, the fixed coordinate sets the frequency of the curve. Doubling $y$ makes the sine wave cycle twice as fast as $x$ changes.

## Why the frequency matters twice

Consider the slice $y=2$. Its height is $\sin(2x)$, where the angle is measured in radians. The chain rule gives the slope $2\cos(2x)$. The angle still changes twice as fast as $x$, so differentiating the slope introduces another factor of two.

At $x=\pi/4$, the angle is $\pi/2$. The height is one and the slope is zero. The slope changes at a rate of $-4$ there, which describes the downward bend at the peak.

If you instead fix $y=0$, every point on the slice has height zero. Both derivatives along that slice vanish.

## Common mistakes to avoid

- **Dropping the fixed coordinate.** A constant multiplier inside the sine still scales the change in its angle.
- **Switching coordinates halfway through.** Differentiating $f_x$ with respect to $y$ measures how a different slice changes the slope.
- **Confusing height with slope.** A peak can have a positive height and zero slope.
- **Equating zero slope with zero curvature.** The peak in the example has a negative second derivative.
