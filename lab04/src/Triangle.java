public class Triangle extends Figure {
    private final Point a, b, c;

    public Triangle(Point a, Point b, Point c) {
        // Перевірка невиродженості: площа > 0
        double area = Math.abs(
            (b.getX() - a.getX()) * (c.getY() - a.getY()) -
            (c.getX() - a.getX()) * (b.getY() - a.getY())
        ) / 2.0;
        if (area < 1e-9) {
            throw new IllegalArgumentException("Triangle is degenerate");
        }
        this.a = a;
        this.b = b;
        this.c = c;
    }

    @Override
    public double getArea() {
        return Math.abs(
            (b.getX() - a.getX()) * (c.getY() - a.getY()) -
            (c.getX() - a.getX()) * (b.getY() - a.getY())
        ) / 2.0;
    }

    @Override
    public Point centroid() {
        // Центроїд трикутника — середнє арифметичне вершин
        double cx = (a.getX() + b.getX() + c.getX()) / 3.0;
        double cy = (a.getY() + b.getY() + c.getY()) / 3.0;
        return new Point(cx, cy);
    }

    @Override
    public String toString() {
        return "Triangle[A" + a + " B" + b + " C" + c + "]";
    }
}