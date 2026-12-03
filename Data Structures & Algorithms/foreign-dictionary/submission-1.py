# ==================================================
# Alien Dictionary — Solution Roadmap
# ==================================================

# 1. Build the Graph (Vertices)
#    تسجيل كل حرف ظهر في الكلمات كـ Vertex.
#    الهدف: ضمان وجود جميع الحروف في الـ Graph،
#    حتى الحروف التي ليس لها أي علاقات.

# 2. Build the Graph (Edges)
#    مقارنة كل كلمتين متجاورتين في القائمة.
#    استخراج أول حرف مختلف فقط لتحديد علاقة الترتيب.
#    إضافة Edge: char1 -> char2
#    مع منع تكرار العلاقات.

# 3. Validate the Input
#    التأكد من عدم وجود Invalid Prefix.
#    إذا كانت كلمة أطول تسبق كلمة أقصر وهي تبدأ بها،
#    فالترتيب غير صالح وإرجاع "".

# 4. Build the In-Degree Map
#    حساب عدد الـ Incoming Edges لكل Vertex.
#    الهدف: معرفة الحروف التي لا يسبقها أي حرف.

# 5. Initialize the Queue
#    إضافة كل Vertex له In-Degree = 0 إلى Queue.
#    هذه الحروف يمكن أن تبدأ بها عملية الترتيب.

# 6. Perform Topological Sort (Kahn's Algorithm)
#    سحب حرف من Queue وإضافته إلى Result.
#    تقليل In-Degree لكل Neighbor له.
#    إذا أصبحت In-Degree لأي Neighbor تساوي 0،
#    نضيفه إلى Queue.

# 7. Detect Cycles
#    مقارنة عدد الحروف في Result بعدد الـ Vertices.
#    إذا كانا مختلفين، يوجد Cycle والترتيب غير صالح.
#    إرجاع "".

# 8. Return the Result
#    تحويل Result إلى String وإرجاعها.
from collections import deque
from collections import defaultdict
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        queue = deque()
        graph = defaultdict(list)
        n = len(words)
        for word in words:
            for char in word:
                graph[char]
        in_degree = {char: 0 for char in graph}
        for i in range(n-1):
            word1 = words[i]
            word2 = words[i+1]
            if len(word1) > len(word2) and word1.startswith(word2):
                return ""
            for l in range(min(len(word1), len(word2))):
                if word1[l] != word2[l]:
                    if word2[l] not in graph[word1[l]]:
                        graph[word1[l]].append(word2[l])
                    break
        for char in graph:
            for neighbor in graph[char]:
                in_degree[neighbor] += 1
        
        for char in in_degree:
            if in_degree[char] == 0:
                queue.append(char)
        result = []
        while queue:
            char = queue.popleft()
            result.append(char)
            for neighbor in graph[char]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
        if len(result) != len(graph):
            return ""
        return "".join(result)

        