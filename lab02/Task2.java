import java.util.Scanner;

public class Task2 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("=== Робота з відрізками ===");

        System.out.println("\n--- Відрізок 1 ---");
        Point s1 = readPoint(sc, "початок");
        Point e1 = readPoint(sc, "кінець");
        Segment seg1 = new Segment(s1, e1);

        System.out.println("\n--- Відрізок 2 ---");
        Point s2 = readPoint(sc, "початок");
        Point e2 = readPoint(sc, "кінець");
        Segment seg2 = new Segment(s2, e2);

        System.out.println();
        System.out.println("Відрізок 1: " + seg1);
        System.out.println("  довжина:  " + seg1.length());
        System.out.println("  середина: " + seg1.middle());

        System.out.println("Відрізок 2: " + seg2);
        System.out.println("  довжина:  " + seg2.length());
        System.out.println("  середина: " + seg2.middle());

        Point p = seg1.intersection(seg2);
        System.out.println();
        System.out.println(p == null
            ? "Відрізки не перетинаються (null)."
            : "Точка перетину: " + p);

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

class Segment {
    private Point start, end;

    public Segment(Point start, Point end) {
        if (start.getX() == end.getX() && start.getY() == end.getY()) {
            throw new IllegalArgumentException(
                "Відрізок вироджений: початок і кінець збігаються");
        }
        this.start = start;
        this.end = end;
    }

    public double length() {
        double dx = end.getX() - start.getX();
        double dy = end.getY() - start.getY();
        return Math.sqrt(dx * dx + dy * dy);
    }

    public Point middle() {
        return new Point(
            (start.getX() + end.getX()) / 2.0,
            (start.getY() + end.getY()) / 2.0
        );
    }

    public Point intersection(Segment another) {
        double x1 = start.getX(),         y1 = start.getY();
        double x2 = end.getX(),           y2 = end.getY();
        double x3 = another.start.getX(), y3 = another.start.getY();
        double x4 = another.end.getX(),   y4 = another.end.getY();

        double denom = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4);
        if (denom == 0) {
            return null;
        }

        double t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / denom;
        double u = ((x1 - x3) * (y1 - y2) - (y1 - y3) * (x1 - x2)) / denom;

        if (t >= 0 && t <= 1 && u >= 0 && u <= 1) {
            double ix = x1 + t * (x2 - x1);
            double iy = y1 + t * (y2 - y1);
            return new Point(ix, iy);
        }
        return null;
    }

    @Override
    public String toString() {
        return "Segment[" + start + " -> " + end + "]";
    }
}