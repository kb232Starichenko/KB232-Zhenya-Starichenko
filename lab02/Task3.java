import java.util.Scanner;

public class Task3 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("=== Робота з трикутником ===");

        System.out.println("\n--- Вершина A ---");
        Point a = readPoint(sc, "A");
        System.out.println("--- Вершина B ---");
        Point b = readPoint(sc, "B");
        System.out.println("--- Вершина C ---");
        Point c = readPoint(sc, "C");

        Triangle t;
        try {
            t = new Triangle(a, b, c);
        } catch (IllegalArgumentException e) {
            System.out.println("\nПомилка: " + e.getMessage());
            sc.close();
            return;
        }

        System.out.println();
        System.out.println("Трикутник: " + t);
        System.out.println("Площа:     " + t.area());
        System.out.println("Центроїд:  " + t.centroid());

        sc.close();
    }

    private static Point readPoint(Scanner sc, String label) {
        double x = readDouble(sc, "  " + label + " x: ");
        double y = readDouble(sc, "  " + label + " y: ");
        return new Point(x, y);
    }

    private static double readDouble(Scanner sc, String prompt) {
        while (true) {
            System.out.print(prompt);
            String line = sc.nextLine().trim().replace(',', '.');
            try {
                return Double.parseDouble(line);
            } catch (NumberFormatException e) {
                System.out.println("Помилка: введіть число (наприклад 1 або 1.5).");
            }
        }
    }
}

class Point {
    private double x, y;

    public Point(double x, double y) {
        this.x = x;
        this.y = y;
    }

    public double getX() { return x; }
    public double getY() { return y; }

    @Override
    public String toString() {
        return "(" + fmt(x) + ";" + fmt(y) + ")";
    }

    private static String fmt(double v) {
        if (v == (long) v) return String.valueOf((long) v);
        return String.valueOf(v);
    }
}

class Triangle {
    private Point a, b, c;

    public Triangle(Point a, Point b, Point c) {
        if (same(a, b) || same(a, c) || same(b, c)) {
            throw new IllegalArgumentException(
                "Трикутник вироджений: вершини збігаються");
        }
        if (areaOf(a, b, c) == 0) {
            throw new IllegalArgumentException(
                "Трикутник вироджений: вершини лежать на одній прямій");
        }
        this.a = a;
        this.b = b;
        this.c = c;
    }

    private static boolean same(Point p1, Point p2) {
        return p1.getX() == p2.getX() && p1.getY() == p2.getY();
    }

    private static double areaOf(Point a, Point b, Point c) {
        return Math.abs(
            (b.getX() - a.getX()) * (c.getY() - a.getY()) -
            (c.getX() - a.getX()) * (b.getY() - a.getY())
        ) / 2.0;
    }

    /** Площа трикутника */
    public double area() {
        return areaOf(a, b, c);
    }

    /** Центроїд (точка перетину медіан) */
    public Point centroid() {
        return new Point(
            (a.getX() + b.getX() + c.getX()) / 3.0,
            (a.getY() + b.getY() + c.getY()) / 3.0
        );
    }

    @Override
    public String toString() {
        return "Triangle[" + a + ", " + b + ", " + c + "]";
    }
}