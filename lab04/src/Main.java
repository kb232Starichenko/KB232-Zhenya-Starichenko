public class Main {
    public static void main(String[] args) {
        Figure[] figures = {
            new Triangle(new Point(0, 0), new Point(4, 0), new Point(0, 3)),
            new Quadrilateral(new Point(0, 0), new Point(4, 0),
                              new Point(4, 4), new Point(0, 4)),
            new Circle(new Point(2, 2), 3.0)
        };

        for (Figure f : figures) {
            System.out.println(f);
            System.out.println("  Area     = " + f.getArea());
            System.out.println("  Centroid = " + f.centroid());
            System.out.println();
        }

        try {
            new Triangle(new Point(0, 0), new Point(1, 1), new Point(2, 2));
        } catch (IllegalArgumentException e) {
            System.out.println("Degenerate triangle: " + e.getMessage());
        }

        try {
            new Quadrilateral(new Point(0, 0), new Point(1, 0),
                              new Point(2, 0), new Point(3, 0));
        } catch (IllegalArgumentException e) {
            System.out.println("Degenerate quadrilateral: " + e.getMessage());
        }

        try {
            new Circle(new Point(0, 0), 0);
        } catch (IllegalArgumentException e) {
            System.out.println("Degenerate circle: " + e.getMessage());
        }
    }
}