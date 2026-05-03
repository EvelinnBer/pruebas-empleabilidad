import java.util.*;

/**
 * AnagramGrouper - Agrupa palabras que son anagramas entre sí.
 *
 * Estrategia: dos palabras son anagramas si tienen exactamente las mismas
 * letras. Al ordenar las letras de cada palabra obtenemos una "clave"
 * única para cada grupo de anagramas.
 *
 * Complejidad: O(n * k log k)  donde n = cantidad de palabras, k = longitud máxima
 */
public class AnagramGrouper {

    /**
     * Genera la clave de agrupación de una palabra.
     * Ejemplo: "eat" -> "aet", "tea" -> "aet", "ate" -> "aet"
     *
     * @param word palabra a procesar
     * @return letras de la palabra ordenadas alfabéticamente
     */
    public static String getKey(String word) {
        char[] chars = word.toLowerCase().toCharArray();
        Arrays.sort(chars);
        return new String(chars);
    }

    /**
     * Agrupa una lista de palabras en sublistas de anagramas.
     *
     * @param words lista de palabras de entrada
     * @return lista de grupos, donde cada grupo contiene palabras anagramas entre sí
     */
    public static List<List<String>> groupAnagrams(List<String> words) {
        if (words == null || words.isEmpty()) {
            return new ArrayList<>();
        }

        // Mapa: clave ordenada -> lista de palabras con esa clave
        Map<String, List<String>> map = new LinkedHashMap<>();

        for (String word : words) {
            String key = getKey(word);
            // Si la clave no existe, crea una nueva lista; luego agrega la palabra
            map.computeIfAbsent(key, k -> new ArrayList<>()).add(word);
        }

        // Retornamos solo los valores (los grupos)
        return new ArrayList<>(map.values());
    }
}
