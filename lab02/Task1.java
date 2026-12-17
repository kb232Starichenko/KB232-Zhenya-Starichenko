import java.util.Scanner;

public class Task1 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("=== Знаходження точки перетину двох прямих ===");
        System.out.println("Пряма задається рівнянням: y = k * x + b");
        System.out.println();

        System.out.println("--- Перша пряма ---");
        double k1 = readDouble(sc, "Введіть коефіцієнт k1: ");
        double b1 = readDouble(sc, "Введіть коефіцієнт b1: ");

        System.out.println();
        System.out.println("--- Друга пряма ---");
        double k2 = readDouble(sc, "Введіть коефіцієнт k2: ");
        double b2 = readDouble(sc, "Введіть коефіцієнт b2: ");

        Line line1 = new Line(k1, b1);
        Line line2 = new Line(k2, b2);

        System.out.println();
        System.out.println("Перша пряма:  " + line1);
        System.out.println("Друга пряма:  " + line2);

        Point p = line1.intersection(line2);

        System.out.println();
        if (p == null) {
            if (k1 == k2 && b1 == b2) {
                System.out.println("Прямі збігаються → null (безліч спільних точок).");
            } else {
                System.out.println("Прямі паралельні → null (точок перетину немає).");
            }
        } else {
            System.out.println("Точка перетину: " + p);
        }

        sc.close();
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

class Line {
    private double k, b;

    public Line(double k, double b) {
        this.k = k;
        this.b = b;
    }

    public Point intersection(Line other) {
        if (this.k == other.k) {
            return null;
        }
        double x = (other.b - this.b) / (this.k - other.k);
        double y = this.k * x + this.b;
        return new Point(x, y);
    }

    @Override
    public String toString() {
        return "y = " + k + "x + " + b;
    }
}