# for x in range(19):
#     i= x+1
#     print("""<tr>
#             <td>"""+str(11-i)+"""</td>
#           <td class="player"""+str(i%3)+""""></td>
#           <td><select name="suits" id="suits"""+str(i)+"""">
#             <option value="none">❎</option>
#             <option value="clubs">♣️</option>
#             <option value="spades">♠️</option>
#             <option value="diamonds">♦️</option>
#             <option value="hearts">♥️</option>
#           </select></td>
#           <td><input id="p1g"""+str(i)+"""" type="number" value="0" min="0" max="10"/></td>
#           <td><input id="p1s"""+str(i)+"""" type="number" value="0" min="0" max="10"/></td>
#           <td><p id="p1t"""+str(i)+""""></p></td>
#           <td><input id="p2g"""+str(i)+"""" type="number" value="0" min="0" max="10"/></td>
#           <td><input id="p2s"""+str(i)+"""" type="number" value="0" min="0" max="10"/></td>
#           <td><p id="p2t"""+str(i)+""""></p></td>
#           <td><input id="p3g"""+str(i)+"""" type="number" value="0" min="0" max="10"/></td>
#           <td><input id="p3s"""+str(i)+"""" type="number" value="0" min="0" max="10"/></td>
#           <td><p id="p3t"""+str(i)+""""></p></td>
#         </tr>""")
    
for x in range(19):
    i= x+1
    print("""<tr>
            <td>"""+str(11-i)+"""</td>
          <td class="player"""+str(i%2)+""""></td>
          <td><select name="suits" id="suits"""+str(i)+"""">
          <option value="not">-</option>
            <option value="none">❎</option>
            <option value="clubs">♣️</option>
            <option value="spades">♠️</option>
            <option value="diamonds">♦️</option>
            <option value="hearts">♥️</option>
          </select></td>
          <td><input id="p1g"""+str(i)+"""" type="number" value="0" min="0" max="10"/></td>
          <td><input id="p1s"""+str(i)+"""" type="number" value="0" min="0" max="10"/></td>
          <td><p id="p1t"""+str(i)+""""></p></td>
          <td><input id="p2g"""+str(i)+"""" type="number" value="0" min="0" max="10"/></td>
          <td><input id="p2s"""+str(i)+"""" type="number" value="0" min="0" max="10"/></td>
          <td><p id="p2t"""+str(i)+""""></p></td>
        </tr>""")

# for y in range(3):
#     p = y+1
#     for x in range(19):
#         i = x+1
#         print(""" 
#             suits"""+str(i)+""" = document.getElementById("suits"""+str(i)+"""").value;
#             if(suits"""+str(i)+""" != "not"){
#             p"""+str(p)+"""g"""+str(i)+""" = parseInt(document.getElementById("p"""+str(p)+"""g"""+str(i)+"""").value);
#             p"""+str(p)+"""s"""+str(i)+""" = parseInt(document.getElementById("p"""+str(p)+"""s"""+str(i)+"""").value);
#             if (p"""+str(p)+"""g"""+str(i)+""" == p"""+str(p)+"""s"""+str(i)+"""){
#             p"""+str(p)+"""total+= 10;
#             }
#             p"""+str(p)+"""total += p"""+str(p)+"""s"""+str(i)+""";
#             document.getElementById("p"""+str(p)+"""t"""+str(i)+"""").innerHTML = p"""+str(p)+"""total;
#             }
#             """)


# for x in range(19):
#     i = x+1
#     print("""
# if (document.getElementById("suits"""+str(i)+"""").value == "none"){
#         noneCount++;
#       }
#       if (document.getElementById("suits"""+str(i)+"""").value == "clubs"){
#         clubsCount++;
#       }
#       if (document.getElementById("suits"""+str(i)+"""").value == "spades"){
#         spadesCount++;
#       }
#       if (document.getElementById("suits"""+str(i)+"""").value == "diamonds"){
#         diamondsCount++;
#       }
#       if (document.getElementById("suits"""+str(i)+"""").value == "hearts"){
#         heartsCount++;
#       }
#       """)


# for y in range(3):
#     p = y+1
#     for x in range(19):
#         i = x+1
#         print("""p"""+str(p)+"""g"""+str(i)+""" = document.getElementById("p"""+str(p)+"""g"""+str(i)+"""").value;
#       p"""+str(p)+"""s"""+str(i)+""" = document.getElementById("p"""+str(p)+"""s"""+str(i)+"""").value;
#       if (p"""+str(p)+"""g"""+str(i)+""" < p"""+str(p)+"""s"""+str(i)+"""){
#         p"""+str(p)+"""under++;
#       }if (p"""+str(p)+"""g"""+str(i)+""" == p"""+str(p)+"""s"""+str(i)+"""){
#         p"""+str(p)+"""right++;
#       }if (p"""+str(p)+"""g"""+str(i)+""" > p"""+str(p)+"""s"""+str(i)+"""){
#         p"""+str(p)+"""over++;
#       }
# """)
