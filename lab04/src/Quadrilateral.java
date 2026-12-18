public class Quadrilateral extends Figure {
    private final Point a, b, c, d;

    public Quadrilateral(Point a, Point b, Point c, Point d) {
        // Перевірка невиродженості через суму площ двох трикутників
        double area1 = triangleArea(a, b, c);
        double area2 = triangleArea(a, c, d);
        if (area1 + area2 < 1e-9) {
            throw new IllegalArgumentException("Quadrilateral is degenerate");
        }
        this.a = a;
        this.b = b;
        this.c = c;
        this.d = d;
    }

    private static double triangleArea(Point p1, Point p2, Point p3) {
        return Math.abs(
            (p2.getX() - p1.getX()) * (p3.getY() - p1.getY()) -
            (p3.getX() - p1.getX()) * (p2.getY() - p1.getY())
        ) / 2.0;
    }

    @Override
    public double getArea() {
        return triangleArea(a, b, c) + triangleArea(a, c, d);
    }

    @Override
    public Point centroid() {
        // Центроїд площі чотирикутника — зважене середнє центроїдів двох трикутників
        double area1 = triangleArea(a, b, c);
        double area2 = triangleArea(a, c, d);
        double totalArea = area1 + area2;

        Point c1 = new Point(
            (a.getX() + b.getX() + c.getX()) / 3.0,
            (a.getY() + b.getY() + c.getY()) / 3.0
        );
        Point c2 = new Point(
            (a.getX() + c.getX() + d.getX()) / 3.0,
            (a.getY() + c.getY() + d.getY()) / 3.0
        );

        double cx = (area1 * c1.getX() + area2 * c2.getX()) / totalArea;
        double cy = (area1 * c1.getY() + area2 * c2.getY()) / totalArea;
        return new Point(cx, cy);
    }

    @Override
    public String toString() {
        return "Quadrilateral[A" + a + " B" + b + " C" + c + " D" + d + "]";
    }
}