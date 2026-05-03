import org.junit.jupiter.api.Test;
import java.util.*;
import static org.junit.jupiter.api.Assertions.*;

/**
 * Pruebas unitarias para AnagramGrouper.
 * Cubre: caso del enunciado, lista vacía, un solo elemento,
 * palabras iguales, y palabras sin anagramas.
 */
public class AnagramGrouperTest {

    // --- Caso del enunciado ---
    @Test
    public void testCasoDelEnunciado() {
        List<String> input = Arrays.asList("eat", "tea", "tan", "ate", "nat", "bat");
        List<List<String>> result = AnagramGrouper.groupAnagrams(input);

        // Debe haber 3 grupos
        assertEquals(3, result.size());

        // Convertimos a conjuntos para comparar sin importar el orden interno
        Set<Set<String>> resultSet = new HashSet<>();
        for (List<String> group : result) {
            resultSet.add(new HashSet<>(group));
        }

        assertTrue(resultSet.contains(new HashSet<>(Arrays.asList("eat", "tea", "ate"))));
        assertTrue(resultSet.contains(new HashSet<>(Arrays.asList("tan", "nat"))));
        assertTrue(resultSet.contains(new HashSet<>(Arrays.asList("bat"))));
    }

    // --- Caso borde: lista vacía ---
    @Test
    public void testListaVacia() {
        List<List<String>> result = AnagramGrouper.groupAnagrams(new ArrayList<>());
        assertNotNull(result);
        assertTrue(result.isEmpty());
    }

    // --- Caso borde: null ---
    @Test
    public void testNull() {
        List<List<String>> result = AnagramGrouper.groupAnagrams(null);
        assertNotNull(result);
        assertTrue(result.isEmpty());
    }

    // --- Caso borde: un solo elemento ---
    @Test
    public void testUnSoloElemento() {
        List<List<String>> result = AnagramGrouper.groupAnagrams(List.of("abc"));
        assertEquals(1, result.size());
        assertEquals(List.of("abc"), result.get(0));
    }

    // --- Palabras iguales (mismo anagrama repetido) ---
    @Test
    public void testPalabrasIguales() {
        List<List<String>> result = AnagramGrouper.groupAnagrams(Arrays.asList("abc", "abc"));
        assertEquals(1, result.size());
        assertEquals(2, result.get(0).size());
    }

    // --- Sin anagramas entre sí ---
    @Test
    public void testSinAnagramas() {
        List<String> input = Arrays.asList("abc", "def", "ghi");
        List<List<String>> result = AnagramGrouper.groupAnagrams(input);
        assertEquals(3, result.size());
        for (List<String> group : result) {
            assertEquals(1, group.size());
        }
    }

    // --- Palabras con mayúsculas y minúsculas mezcladas ---
    @Test
    public void testMayusculasMinusculas() {
        List<String> input = Arrays.asList("Eat", "tea", "ATE");
        List<List<String>> result = AnagramGrouper.groupAnagrams(input);
        assertEquals(1, result.size());
        assertEquals(3, result.get(0).size());
    }
}
